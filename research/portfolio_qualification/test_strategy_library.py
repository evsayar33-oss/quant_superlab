import base64,gzip,hashlib,io,json,sqlite3,tempfile,unittest,zlib,zipfile
from pathlib import Path
from unittest.mock import patch
from research.portfolio_qualification import strategy_library as L

class FakeDownload:
    def __init__(self):self.assets={}
    def download(self,url,path,size,sha=None,blob=None):
        data=self.assets[url];assert len(data)==size
        h=hashlib.sha256(data).hexdigest()
        if sha and h!=sha:raise ValueError('SOURCE_CONTENT_HASH_MISMATCH')
        if blob and hashlib.sha1(f'blob {size}\0'.encode()+data).hexdigest()!=blob:raise ValueError('SOURCE_CONTENT_HASH_MISMATCH')
        path.write_bytes(data);return h

class LibraryTests(unittest.TestCase):
    def test_forecast_dated_growth_and_missing(self):
        pts=[{'at':f'2026-12-0{i}T00:00:00+00:00','bytes':x} for i,x in [(1,100),(2,120),(3,150),(4,145),(5,175)]]
        f=L.forecast(pts,250);self.assertEqual(f['estimated_days'],2.5);self.assertEqual(f['status'],'PROJECTED_WITHIN_30_DAYS')
        self.assertEqual(L.forecast([],250)['status'],'UNKNOWN')
        self.assertIsNone(L.forecast(pts[:1],250)['estimated_days'])
        self.assertEqual(L.forecast(pts,150)['status'],'AT_WARNING')

    def test_registry_only_native_accept_and_fail_beats_profit(self):
        a={'repo':'quant_superlab','path':'decisions/registry.json','url':'native'}
        row={'id':'H1','verdict':'ACCEPT','metrics':{'net':.2}}
        self.assertEqual(L.classification(row,a),'SOURCE_REGISTRY_ACCEPT_NOT_NEW_AUTHORIZATION')
        self.assertNotEqual(L.classification(row,{**a,'repo':'eaverse'}),'SOURCE_REGISTRY_ACCEPT_NOT_NEW_AUTHORIZATION')
        self.assertEqual(L.classification({'status':'recheck_rejected','metrics':{'net':.9}},a),'SOURCE_REPORTED_FAILURE_OR_BLOCK')
        self.assertFalse(L.Search(positive=True).matches({'status':'historical_loss','metrics':{'net':.9}},'',a))

    def test_private_guard_and_search_balancing(self):
        api=L.GitHub('never-print')
        with self.assertRaisesRegex(ValueError,'PRIVATE'):api.api('repos/evsayar33-oss/us_f1_bot')
        with tempfile.TemporaryDirectory() as d:
            with self.assertRaisesRegex(ValueError,'UNTRUSTED_DOWNLOAD'):
                api.download('https://raw.githubusercontent.com/evsayar33-oss/us_f1_bot/main/data/state.json',Path(d)/'data',1)
        q=L.Search('sma',limit=2)
        for repo in ('eaverse','quant_superlab'):
            for i in range(5):q.add({'id':str(i),'rule':'sma'},str(i),{'repo':repo,'url':repo})
        r=q.report();self.assertEqual(r['matching_records'],10);self.assertEqual({x['source']['repo'] for x in r['records']},{'eaverse','quant_superlab'});self.assertTrue(r['results_truncated'])

    def test_exact_archived_db_lookup_and_proof(self):
        with tempfile.TemporaryDirectory() as d:
            p=Path(d)/'db.sqlite';db=sqlite3.connect(p)
            db.executescript('CREATE TABLE attempts(version TEXT,asset TEXT,id TEXT,spec TEXT,policy TEXT,discovered TEXT,validated TEXT);CREATE TABLE history_archives(sha TEXT,url TEXT,records INT);')
            record={'version':'v','asset':'CRYPTO:A','id':'rule1','spec':'{"rule":"ema"}','policy':'{}','discovered':'{"metrics":{"net":0.3}}','validated':'{"metrics":{"net":0.1}}'}
            payload=L.canonical({'type':'technical','row':record})+b'\n'
            raw=gzip.compress(payload,mtime=0);h=hashlib.sha256(raw).hexdigest();tag='research-history-2026-12';name='research-'+h+'.jsonl.gz';url=f'https://github.com/{L.OWNER}/eaverse/releases/download/{tag}/{name}'
            db.execute('INSERT INTO history_archives VALUES(?,?,?)',(h,url,1));db.execute('INSERT INTO attempts VALUES(?,?,?,?,?,?,?)',('v','CRYPTO:A','rule1','','',json.dumps({'archive':h,'outcome':'screened_research_only','validation_metrics':{'net':.1}}),None));db.commit();db.close()
            api=FakeDownload();api.assets[url]=raw;api.api=lambda path:{'assets':[{'name':name,'state':'uploaded','size':len(raw)}]}
            q=L.Search(identity='rule1');self.assertEqual(L.query_eaverse_db(p,{'repo':'eaverse','url':'checkpoint'},q,api,Path(d),asset='CRYPTO:A'),1)
            result=q.report()['records'][0];self.assertEqual(result['verified_archive_detail']['record']['spec'],{'rule':'ema'});self.assertEqual(result['detail_locator']['sha256'],h)
            self.assertFalse(result['trade_authorized_by_library'])
            (Path(d)/name).unlink();api.assets[url]=bytes(len(raw));q=L.Search(identity='rule1');L.query_eaverse_db(p,{'repo':'eaverse','url':'checkpoint'},q,api,Path(d),asset='CRYPTO:A');self.assertIn('archive_detail_error',q.hits[0]);self.assertNotIn('verified_archive_detail',q.hits[0])

    def test_ear_mixed_shards_and_cross_fragment_chain(self):
        api=FakeDownload();rows=[];b={'observed_ms':1,'attempts':[{'rule_id':'r','stats':{'net_mean':.1},'rule':{'terms':['ema']}}]}
        enc=base64.b64encode(zlib.compress(L.canonical(b))).decode();pieces=[enc[:len(enc)//2],enc[len(enc)//2:]];prior='GENESIS'
        for i,piece in enumerate(pieces):
            item={'observed_ms':1,'scan_utc_ms':1+i,'prev_sha256':prior,'compressed':piece,'fragment':{'id':L.digest(enc),'total':2,'index':i}};prior=L.digest(item);item['sha256']=prior
            raw=L.canonical(item)+b'\n';h=hashlib.sha256(raw).hexdigest();base=f'v18-shard-{i:06d}-{h}';packed=gzip.compress(raw,mtime=0) if i else raw;transport=hashlib.sha256(packed).hexdigest();asset=base+(f'-{transport}.jsonl.gz' if i else '.jsonl')
            row={'name':f'ledger-{i:06d}.jsonl','asset':asset,'sha256':h,'bytes':len(raw)}
            if i:row.update(encoding='gzip',transport_sha256=transport,transport_bytes=len(packed))
            rows.append(row);api.assets[f'https://github.com/{L.OWNER}/early_accumulation_radar/releases/download/{L.EAR_TAG}/{asset}']=packed
        man={'schema':'EAR.v18.archive.v1','shards':rows}
        with tempfile.TemporaryDirectory() as d:
            out=list(L.ear_batches(api,man,{},Path(d)));self.assertEqual(out[0][0],b);self.assertEqual(out[0][1],prior);self.assertEqual(len(out[0][3]),2)
            self.assertEqual(list(Path(d).iterdir()),[])
            rows[1]['sha256']='a'*64
            with self.assertRaises(ValueError):list(L.ear_batches(api,man,{},Path(d)))

    def test_ear_zstd_shard_verified_without_changing_logical_chain(self):
        import subprocess
        api=FakeDownload()
        batch={'observed_ms':1,'attempts':[],'payload':'a'*4000}
        item={'observed_ms':1,'scan_utc_ms':1,'prev_sha256':'GENESIS',
              'compressed':base64.b64encode(zlib.compress(L.canonical(batch))).decode()}
        h=L.digest(item);item['sha256']=h
        raw=L.canonical(item)+b'\n'
        encoded=subprocess.run(['zstd','-q','-9','-c'],input=raw,check=True,capture_output=True).stdout
        rawsha=hashlib.sha256(raw).hexdigest();transport=hashlib.sha256(encoded).hexdigest()
        asset=f'v18-shard-000000-{rawsha}-{transport}.jsonl.zst'
        row={'name':'ledger-000000.jsonl','asset':asset,'sha256':rawsha,'bytes':len(raw),
             'encoding':'zstd','transport_sha256':transport,'transport_bytes':len(encoded)}
        manifest={'schema':'EAR.v18.archive.v1','shards':[row]}
        url=f'https://github.com/{L.OWNER}/early_accumulation_radar/releases/download/{L.EAR_TAG}/{asset}'
        api.assets[url]=encoded
        with tempfile.TemporaryDirectory() as d:
            out=list(L.ear_batches(api,manifest,{},Path(d)))
            self.assertEqual(out[0][0],batch)
            self.assertEqual(out[0][1],h)
            self.assertFalse(list(Path(d).iterdir()))
            row['bytes']-=1
            with self.assertRaises(ValueError):list(L.ear_batches(api,manifest,{},Path(d)))
            row['bytes']+=1
            row['encoding']='unknown'
            with self.assertRaises(ValueError):list(L.ear_batches(api,manifest,{},Path(d)))

    @patch.object(L.ev, "available_bytes", return_value=1024 * 1024)
    def test_guardian_archives_locator_and_verified_exact_zip_retrieval(self, _available_bytes):
        api=FakeDownload();repo='quant_superlab';aid='1234';tag='evidence-archive-2'
        raw=io.BytesIO()
        with zipfile.ZipFile(raw,'w') as z:
            z.writestr('research/report.json',json.dumps({'id':'rule1','rule':'sma','status':'REJECT','net':1}))
            z.writestr('../unsafe.json','{}')
        payload=raw.getvalue();h=hashlib.sha256(payload).hexdigest()
        receipt={'repository':L.OWNER+'/'+repo,'artifact':{'id':int(aid),'name':'historical-study','size_in_bytes':len(payload)},
                 'sha256':h,'bytes':len(payload),'release_tag':tag,'round_trip_verified':True}
        rb=L.canonical(receipt)
        def asset(ext,body):
            return {'name':f'artifact-{aid}.{ext}','state':'uploaded','size':len(body),'digest':'sha256:'+hashlib.sha256(body).hexdigest()}
        api.api=lambda path:[{'id':1,'tag_name':tag,'assets':[asset('zip',payload),asset('json',rb)]}]
        loc=list(L.guardian_sources(api,repo))[0]
        api.assets.update({loc['url']:payload,loc['receipt_url']:rb})
        with patch.object(L.ev, 'available_bytes', return_value=L.MIB):
            q=L.scan(api,{'sources':[loc]},L.Search(identity='rule1'),repo,archive_id=aid)
        self.assertEqual(q['records'][0]['record']['rule'],'sma')
        self.assertEqual(q['records'][0]['verified_guardian_archive_sha256'],h)
        self.assertEqual(q['records'][0]['classification'],'SOURCE_REPORTED_FAILURE_OR_BLOCK')
        self.assertEqual(q['sources_checked'][0]['status'],'PARTIAL_ARCHIVE_MEMBERS')
        self.assertFalse(q['trade_authorized'])
        with patch.object(L.ev, 'available_bytes', return_value=0):
            q=L.scan(api,{'sources':[loc]},L.Search(identity='rule1'),repo,archive_id=aid)
        self.assertFalse(q['records'])
        self.assertEqual(q['sources_checked'][0]['status'],'PARTIAL_ARCHIVE_MEMBERS')
        self.assertEqual(q['sources_checked'][0]['deferred_count'],2)
        self.assertEqual(q['sources_checked'][0]['records_scanned'],0)
        api.assets[loc['url']]=bytes(len(payload))
        q=L.scan(api,{'sources':[loc]},L.Search(),repo,archive_id=aid)
        self.assertFalse(q['records']);self.assertEqual(q['sources_checked'][0]['status'],'SOURCE_READ_FAILED_OR_INCOMPLETE')

    def test_paged_index_roundtrip_and_tamper(self):
        cat={'schema':L.SCHEMA,'private_research_included':False,'sources':[{'repo':'eaverse','url':str(i)} for i in range(600)]}
        with tempfile.TemporaryDirectory() as d:
            path=Path(d)/'catalog.json';L.write_catalog(cat,path)
            self.assertEqual(L.load_index(path)['sources'],cat['sources']);self.assertEqual(len(json.loads(path.read_text())['source_pages']),3)
            (Path(d)/'sources/eaverse-000001.json').write_text('[]')
            with self.assertRaisesRegex(ValueError,'PAGE_HASH'):L.load_index(path)

    def test_catalog_missing_has_explicit_status_and_never_touches_private(self):
        class Fake:
            def api(self,path):
                self.assertNotPrivate(path)
                if path.endswith('/quant_superlab'):return {'private':False,'visibility':'public','default_branch':'main'}
                if '/commits/' in path:return {'sha':'a'*40}
                if '/git/trees/' in path:return {'tree':[{'type':'blob','path':'decisions/registry.json','sha':'b'*40,'size':15}]}
                raise OSError('missing')
            def assertNotPrivate(self,path):assert 'us_f1_bot' not in path
        a=L.catalog(Fake());self.assertEqual(len(a['projects']),14)
        self.assertEqual([x['status'] for x in a['projects'] if x['repo']=='us_f1_bot'],['PRIVATE_LOCAL_QUERY_ONLY'])
        self.assertEqual({s['commit'] for s in a['sources']},{'a'*40});self.assertTrue(any(x['errors'] for x in a['projects']))



    def test_scanner_library_sources_share_summary_contract_without_unpublished_mesh_branch(self):
        for repo in ('bist_scanner','US_SCANNER'):
            self.assertIn(repo,L.NATIVE_SOURCES)
            self.assertNotIn(repo,L.LOCAL_MESH_PRODUCERS)
            self.assertEqual({p for _,_,p,_ in L.LIBRARY_SOURCES[repo]}, {'latest.json','checkpoint.json'})
            self.assertEqual(L.EXTRA[repo],{'fsi-state':('receipts/',)})
            class Fake:
                def api(self,path):
                    if path.endswith('/'+repo):return {'private':False,'visibility':'public','default_branch':'main'}
                    if '/commits/' in path:return {'sha':'a'*40}
                    if '/git/trees/' in path:return {'tree':[{'type':'blob','path':p,'sha':'b'*40,'size':15}
                        for p in ('latest.json','checkpoint.json','receipts/2026-12/1-1.json','state.json')]}
                    raise OSError('missing')
            result=L.catalog(Fake(),only=repo)
            self.assertEqual({x['path'] for x in result['sources']},
                             {'latest.json','checkpoint.json','receipts/2026-12/1-1.json'})
            self.assertFalse(result['trade_authorized'])

    def test_temel_islem_native_summary_and_library_gzip_query(self):
        repo='temel_islem'
        self.assertIn(repo,L.NATIVE_SOURCES)
        self.assertNotIn(repo,L.LOCAL_MESH_PRODUCERS)
        source=L.LIBRARY_SOURCES[repo]
        obj={'groups':[{'status':'POSITIVE_RESEARCH_CANDIDATE','group':['BTC','5m'],'net_bps':[3,1,-2]},
                       {'status':'INSUFFICIENT_DATA','group':['ETH','5m']}],
             'trade_authorized':False}
        payload=gzip.compress(L.canonical(obj))
        path='research_reviews/2026-12-05.json.gz'
        def blob(p,data):
            return {'type':'blob','path':p,'sha':hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest(),'size':len(data)}
        blobs={p:L.canonical({'status':'PENDING'}) for _,_,p,_ in source}
        blobs[path]=payload
        blobs['ledger/2026-12-05.jsonl']=b'raw excluded'
        class Fake(FakeDownload):
            def api(self, endpoint):
                if endpoint.endswith('/'+repo):return {'private':False,'visibility':'public','default_branch':'main'}
                if '/commits/' in endpoint:return {'sha':'a'*40}
                if '/git/trees/' in endpoint:return {'tree':[blob(p,b) for p,b in blobs.items()]}
                raise OSError('missing')
        api=Fake()
        cat=L.catalog(api,only=repo)
        self.assertEqual({s['path'] for s in cat['sources']},set(blobs)-{'ledger/2026-12-05.jsonl'})
        for loc in cat['sources']:api.assets[loc['download']]=blobs[loc['path']]
        with tempfile.TemporaryDirectory() as d:
            idx=Path(d)/'index.json';L.write_catalog(cat,idx);cat=L.load_index(idx)
        result=L.scan(api,cat,L.Search(positive=True),repo)
        self.assertEqual(result['matching_records'],1)
        hit=result['records'][0]
        self.assertEqual(hit['source']['path'],path)
        self.assertFalse(hit['trade_authorized_by_library'])
        self.assertFalse(result['trade_authorized'])
        with patch.object(L,'MAX_DOCUMENT',20),tempfile.TemporaryDirectory() as d:
            p=Path(d)/'source';p.write_bytes(payload)
            with self.assertRaisesRegex(ValueError,'GZIP_DOCUMENT_MEMORY_CAPACITY'):
                list(L.document_records(p,path))

    def test_receipt_hints_find_positive_archives_without_zip_download(self):
        api=FakeDownload();repo='quant_superlab';aid='1234';tag='evidence-archive-2'
        payload=b'not downloaded in locator-only query';h=hashlib.sha256(payload).hexdigest()
        receipt={'repository':L.OWNER+'/'+repo,'artifact':{'id':int(aid),'name':'historical-study','size_in_bytes':len(payload)},
                 'sha256':h,'bytes':len(payload),'release_tag':tag,'round_trip_verified':True,
                 'research_outcomes':{'schema':'guardian.research-outcomes.v1','review_only':True,
                  'trade_authorized':False,'preserve_all':True,'coverage':'partial_or_unavailable',
                  'counts':{'source_positive_label':2,'source_negative_label':1}}}
        rb=L.canonical(receipt)
        def asset(ext,body):
            return {'name':f'artifact-{aid}.{ext}','state':'uploaded','size':len(body),'digest':'sha256:'+hashlib.sha256(body).hexdigest()}
        api.api=lambda path:[{'id':1,'tag_name':tag,'assets':[asset('zip',payload),asset('json',rb)]}]
        loc=list(L.guardian_sources(api,repo))[0]
        api.assets[loc['receipt_url']]=rb  # no ZIP available
        q=L.scan(api,{'sources':[loc]},L.Search(positive=True),repo,archive=True)
        self.assertEqual(q['records'][0]['classification'],'GUARDIAN_POSITIVE_HINT_REVIEW_ONLY')
        self.assertEqual(q['sources_checked'][0]['status'],'RECEIPT_ONLY_ARCHIVE_NOT_READ')
        self.assertFalse(q['records'][0]['trade_authorized_by_library'])
        self.assertEqual(L.classification(receipt,loc),'UNCLASSIFIED_SOURCE_RECORD')
        forged={**receipt,'research_outcomes':{**receipt['research_outcomes'],'trade_authorized':True}}
        marked={**loc,'receipt_metadata_only':True,'integrity':'verified_guardian_receipt'}
        self.assertIsNone(L.receipt_outcome_classification(forged,marked))
        self.assertEqual(L.classification({'metrics':{'net':.2,'net_return':-.1}},loc),'SOURCE_MIXED_METRICS_REVIEW_ONLY')



class EaverseReleaseSelectionTests(unittest.TestCase):
    def panel(self, seq, raw, suffix):
        name=f'paper-panel-{seq:012d}-0001-{hashlib.sha256(raw).hexdigest()}{suffix}'
        return {'name': name, 'size': len(raw), 'state': 'uploaded'}

    def test_select_latest_valid_panel_mixed_formats_and_query(self):
        old=L.canonical({'id':'old'})
        new=gzip.compress(L.canonical({'id':'current'}),mtime=0)
        legacy=self.panel(98,old,'.json')
        compressed=self.panel(99,new,'.json.gz')
        unavailable={**self.panel(100,new,'.json.gz'),'state':'new'}
        unrelated=self.panel(101,new,'.json.gz.bak')
        full={'name':'state-00000000000000000103-'+'a'*64+'.sqlite.zst','size':7,'state':'uploaded'}
        delta={'name':'state-delta-00000000000000000104-'+'b'*64+'.sqlite.zst','size':6,'state':'uploaded'}
        class Fake(FakeDownload):
            def api(self,path):
                if path.endswith('/eaverse'):return {'private':False,'visibility':'public','default_branch':'main'}
                if path.endswith('/releases/tags/research-state-v1'):return {'assets':[delta,unrelated,unavailable,compressed,legacy,full]}
                if '/commits/' in path:return {'sha':'f'*40}
                if '/git/trees/' in path:return {'tree':[]}
                raise OSError('optional evidence unavailable')
        api=Fake()
        cat=L.catalog(api,only='eaverse')
        selected={x['kind']:x for x in cat['sources']}
        self.assertEqual(selected['eaverse_checkpoint']['name'],full['name'])
        self.assertEqual(selected['eaverse_panel']['name'],compressed['name'])
        api.assets[selected['eaverse_panel']['url']]=new
        r=L.scan(api,cat,L.Search(identity='current'),'eaverse')
        self.assertEqual(r['matching_records'],1)
        self.assertEqual(r['records'][0]['source']['sha256'],hashlib.sha256(new).hexdigest())
        self.assertFalse(r['trade_authorized'])
        api.assets[selected['eaverse_panel']['url']]=bytes(len(new))
        corrupt=L.scan(api,cat,L.Search(identity='current'),'eaverse')
        self.assertEqual(corrupt['matching_records'],0)
        self.assertIn('SOURCE_CONTENT_HASH_MISMATCH',corrupt['sources_checked'][-1]['error'])
        legacy_loc=L.release_locator('eaverse','research-state-v1',legacy,hashlib.sha256(old).hexdigest(),'eaverse_panel')
        api.assets[legacy_loc['url']]=old
        self.assertEqual(L.scan(api,{'sources':[legacy_loc]},L.Search(identity='old'),'eaverse')['matching_records'],1)

    def test_expired_catalog_pins_never_re_resolve_or_substitute(self):
        from urllib.error import HTTPError
        a=self.panel(98,b'old','.json')
        panel=L.release_locator('eaverse','research-state-v1',a,hashlib.sha256(b'old').hexdigest(),'eaverse_panel')
        sy={'name':'state-00000000000000000100-'+'a'*64+'.sqlite.zst','size':7}
        full=L.release_locator('eaverse','research-state-v1',sy,'a'*64,'eaverse_checkpoint')
        class Expired:
            seen=[]
            def api(self,path):raise AssertionError('must not fetch any replacement metadata')
            def download(self,url,path,size,sha=None):
                self.seen.append(url)
                raise HTTPError(url,404 if url==full['url'] else 410,'Gone',None,None)
        api=Expired()
        r=L.scan(api,{'sources':[panel,full]},L.Search(),'eaverse',deep=True)
        self.assertEqual(api.seen,[full['url'],panel['url']])
        self.assertEqual(r['matching_records'],0)
        self.assertEqual([x['http_code'] for x in r['sources_checked']],[404,410])
        self.assertTrue(all(x['status']=='EAVERSE_PINNED_ASSET_GONE_OR_UNAVAILABLE' for x in r['sources_checked']))
        self.assertEqual([x['source'] for x in r['sources_checked']],[full,panel])

if __name__=='__main__':unittest.main()
