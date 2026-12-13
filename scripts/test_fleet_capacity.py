import base64,json,unittest
from datetime import datetime,timezone,timedelta
from fleet_capacity import coordinate,measure

NOW=datetime(2026,12,13,tzinfo=timezone.utc)

def report(repo,age=0,release='MEASURED',status='ok'):
    h={'repository':repo,'observed_at':(NOW-timedelta(hours=age)).isoformat(),'status':status,
       'release_inventory_status':release,'metrics':{'repository_bytes':20,'artifact_bytes':4,'cache_bytes':5,'release_asset_bytes':6},
       'operational_warning_budgets':{'repository_bytes':10}}
    b=json.dumps(h).encode()
    return {'encoding':'base64','size':len(b),'content':base64.b64encode(b).decode()}

class FleetTests(unittest.TestCase):
    def test_scope_and_partial_totals(self):
        def request(path):
            if path.startswith('users/'):
                return [{'name':n,'owner':{'login':'owner'},'private':p,'archived':a}
                        for n,p,a in [('one',False,False),('two',False,False),('private',True,False),('old',False,True)]]
            if 'owner/one/' in path:return report('owner/one')
            if 'owner/two/' in path:return report('owner/two',release='INCOMPLETE')
            raise AssertionError(path)
        r=coordinate('owner',NOW,request)
        self.assertEqual(len(r['repositories']),2)
        self.assertEqual(r['totals']['release_asset_bytes']['measured_bytes'],6)
        self.assertFalse(r['totals']['release_asset_bytes']['complete_measured_scope'])
        self.assertEqual(len(r['priority']),2)
        self.assertEqual(r['billing_quota'],'UNKNOWN')
    def test_private_host_only_requires_verified_private_scope(self):
        def request(path):
            if path.startswith('users/'):return []
            if path=='repos/owner/host':return {'full_name':'owner/host','private':True,'archived':False}
            if 'owner/host/' in path:return report('owner/host')
            raise AssertionError(path)
        r=coordinate('owner',NOW,request,private_host='owner/host')
        self.assertEqual(r['scope'],'PUBLIC_ACTIVE_PLUS_PRIVATE_HOST')
        self.assertEqual(r['totals']['release_asset_bytes']['covered'],1)
        with self.assertRaises(ValueError):coordinate('owner',NOW,request,private_host='other/host')
    def test_stale_and_wrong_identity_never_count(self):
        self.assertEqual(measure('owner/one',NOW,lambda _:report('owner/one',age=37))['status'],'STALE')
        self.assertEqual(measure('owner/one',NOW,lambda _:report('owner/two'))['metrics'],{})
        self.assertEqual(measure('owner/one',NOW,lambda _:report('owner/one',status='incomplete'))['metrics'],{})

    def test_native_freshness_is_independent_of_capacity_and_recomputed(self):
        def read(age,status):
            env=report("owner/one",status="incomplete")
            h=json.loads(base64.b64decode(env["content"]))
            h["native_evidence_health"]={"schema":1,"status":status,
                "observed_at":(NOW-timedelta(hours=age)).isoformat(),
                "freshness_budget_hours":6,"receipt_pin":"a"*40}
            b=json.dumps(h).encode()
            return {"encoding":"base64","size":len(b),"content":base64.b64encode(b).decode()}
        r=measure("owner/one",NOW,lambda _:read(8,"FRESH_RECEIPT"))
        self.assertEqual(r["status"],"INCOMPLETE")
        self.assertEqual(r["native_evidence"]["status"],"STALE_RECEIPT")
        self.assertEqual(r["metrics"],{})
        self.assertEqual(measure("owner/one",NOW,lambda _:read(1,"SOURCE_REPORTED_FAILURE"))["native_evidence"]["status"],"SOURCE_REPORTED_FAILURE")

    def test_public_fleet_never_reads_private_receipt(self):
        def request(path):
            if path.startswith("users/"):
                return [{"name":"hidden","owner":{"login":"owner"},"private":True,"archived":False}]
            raise AssertionError(path)
        r=coordinate("owner",NOW,request)
        self.assertEqual(r["native_evidence_summary"]["expected"],0)
        self.assertEqual(r["native_evidence_priority"],[])

if __name__=='__main__':unittest.main()
