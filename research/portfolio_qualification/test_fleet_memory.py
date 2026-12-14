import json
import base64
import hashlib
from datetime import datetime,timezone
from pathlib import Path
from unittest.mock import patch
import tempfile
import unittest
from research.portfolio_qualification import fleet_memory as m

class FleetMemoryTests(unittest.TestCase):
    def test_receipt_identity_dedup_revision_and_private_denial(self):
        projects=[{"name":"early_accumulation_radar","source_visibility":"public"},
                  {"name":"us_f1_bot","source_visibility":"private"}]
        repo="evsayar33-oss/early_accumulation_radar";scope=[repo,"research","latest.json"]
        clock="2026-12-14T12:00:00+00:00";blob=b"receipt-one"
        def gitsha(raw):return hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
        pin=gitsha(blob)
        calls=[]
        def fetch(url,token):
            calls.append(url)
            self.assertNotIn("us_f1_bot",url)
            if "/git/ref/" in url:return json.dumps({"object":{"sha":"a"*40}})
            if "/git/blobs/" in url:
                self.assertIsNone(token)
                return json.dumps({"sha":pin,"size":len(blob),"encoding":"base64","content":base64.b64encode(blob).decode()})
            if "raw.githubusercontent" not in url:return json.dumps({"private":False,"visibility":"public","archived":False})
            self.assertIsNone(token)
            row={"receipt_scope":scope,"receipt_pin":pin,"observed_at":clock,
                 "receipt_identity":m.hashlib.sha256(json.dumps([*scope,pin],separators=(",",":")).encode()).hexdigest(),
                 "trade_authorized":False,"status":"FRESH_RECEIPT","source_counts":{"total_actual_tests":100}}
            return json.dumps({"observed_at":"2026-12-14T14:00:00+00:00","native_evidence_health":row})
        now=datetime(2026,12,14,15,tzinfo=timezone.utc)
        with tempfile.TemporaryDirectory() as td:
            p=Path(td)
            a=m.collect(p,projects,fetch,"test",now,True)
            self.assertEqual(a["durable_records"],1)
            self.assertFalse(a["full_trial_ledger_verified"])
            self.assertEqual(a["native_blob_content_verified_count"],1)
            self.assertEqual(m.collect(p,projects,fetch,"test",now,True)["new_receipts"],0)
            blob=b"receipt-two";pin=gitsha(blob)
            b=m.collect(p,projects,fetch,"test",now,True)
            self.assertEqual(b["durable_records"],2)
            self.assertEqual(b["repos"][0]["status"],"SOURCE_REVISION")
            blob=b"receipt-one";pin=gitsha(blob)
            self.assertEqual(m.collect(p,projects,fetch,"test",now,True)["new_receipts"],0)
            path=next(p.glob("journal-*.jsonl"))
            path.write_text(path.read_text().replace('"total_actual_tests":100','"total_actual_tests":999',1))
            with self.assertRaises(ValueError):m.read_history(p)

    def test_existing_receipt_proof_upgrade_is_not_new_observation(self):
        repo=m.OWNER+"/example"; scope=[repo,"main","evidence.json"]
        project={"name":"example","source_visibility":"public"}
        now=datetime(2026,12,14,15,tzinfo=timezone.utc)
        row={"repo":repo,"status":"SOURCE_RECEIPT_OBSERVED","receipt_identity":"b"*64,
             "source_scope":scope,"source_pin":"a"*40,"source_observed_at":"2026-12-14T12:00:00+00:00",
             "health_observed_at":"2026-12-14T14:00:00+00:00","native_blob_proof":"NATIVE_BLOB_UNAVAILABLE"}
        with tempfile.TemporaryDirectory() as td, patch.object(m,"source",side_effect=lambda *args:dict(row)):
            root=Path(td)
            first=m.collect(root,[project],now=now,write=True)
            self.assertEqual(first["new_receipts"],1)
            row["native_blob_proof"]="NATIVE_BLOB_CONTENT_VERIFIED"
            upgraded=m.collect(root,[project],now=now,write=True)
            self.assertEqual(upgraded["new_receipts"],0)
            self.assertEqual(upgraded["proof_upgrades"],1)
            self.assertEqual(upgraded["durable_content_verified_count"],1)
            self.assertEqual(upgraded["durable_records"],2)
            row["native_blob_proof"]="NATIVE_BLOB_UNAVAILABLE"
            later=m.collect(root,[project],now=now,write=True)
            self.assertEqual(later["proof_upgrades"],0)
            self.assertEqual(later["native_blob_content_verified_count"],0)
            self.assertEqual(later["durable_content_verified_count"],1)
            self.assertEqual(later["durable_records"],2)
            row["native_blob_proof"]="NATIVE_BLOB_CONTENT_VERIFIED"
            self.assertEqual(m.collect(root,[project],now=now,write=True)["proof_upgrades"],0)
            self.assertFalse(later["full_trial_ledger_verified"])
            self.assertFalse(later["trade_authorized"])

    def test_native_blob_mismatch_is_not_verified(self):
        raw=b"native public evidence";pin=hashlib.sha1(f"blob {len(raw)}\0".encode()+raw).hexdigest()
        def fetch(url,token):
            self.assertIsNone(token)
            return json.dumps({"sha":pin,"size":len(raw),"encoding":"base64","content":base64.b64encode(b"x"*len(raw)).decode()})
        self.assertEqual(m.verify_git_blob("owner/repo",pin,fetch),"NATIVE_BLOB_DIGEST_MISMATCH")
        self.assertEqual(m.verify_git_blob("owner/repo","a"*64,fetch),"NATIVE_RELEASE_PROOF_NOT_CHECKED")

    def test_different_native_scope_has_own_clock(self):
        project={"name":"example","source_visibility":"public"};repo="evsayar33-oss/example"
        now=datetime(2026,12,14,15,tzinfo=timezone.utc)
        path="first.json";clock="2026-12-14T12:00:00+00:00";pin="a"*40
        def fetch(url,token):
            if "/git/ref/" in url:return json.dumps({"object":{"sha":"c"*40}})
            if "/git/blobs/" in url:return "{}"
            if "raw.githubusercontent" not in url:return json.dumps({"private":False,"visibility":"public","archived":False})
            scope=[repo,"main",path]
            row={"receipt_scope":scope,"receipt_pin":pin,"observed_at":clock,
                 "receipt_identity":hashlib.sha256(json.dumps([*scope,pin],separators=(",",":")).encode()).hexdigest(),
                 "trade_authorized":False,"status":"FRESH_RECEIPT","source_counts":{}}
            return json.dumps({"observed_at":"2026-12-14T14:00:00+00:00","native_evidence_health":row})
        with tempfile.TemporaryDirectory() as td:
            root=Path(td)
            self.assertEqual(m.collect(root,[project],fetch,None,now,True)["durable_records"],1)
            path="second.json";clock="2026-12-13T12:00:00+00:00"
            self.assertEqual(m.collect(root,[project],fetch,None,now,True)["durable_records"],2)
            path="first.json"
            self.assertEqual(m.collect(root,[project],fetch,None,now,True)["repos"][0]["status"],"OLDER_RECEIPT_NOT_APPENDED")

    def test_large_blob_fallback_verifies_bytes_without_credentials(self):
        raw=b"native archive receipt";pin=hashlib.sha1(b"blob "+str(len(raw)).encode()+bytes([0])+raw).hexdigest()
        def unavailable(url,token):
            self.assertIsNone(token)
            raise ValueError("SOURCE_OVERSIZE")
        def binary(url,accept):
            self.assertTrue(url.endswith("/git/blobs/"+pin))
            self.assertEqual(accept,"application/vnd.github.raw+json")
            return raw
        self.assertEqual(m.verify_git_blob("owner/repo",pin,unavailable,binary),"NATIVE_BLOB_CONTENT_VERIFIED")
        self.assertEqual(m.verify_git_blob("owner/repo",pin,unavailable,lambda *_:b"tamper"),"NATIVE_BLOB_DIGEST_MISMATCH")

    def test_release_native_content_and_digest(self):
        raw=b"native compressed panel";pin=hashlib.sha256(raw).hexdigest()
        repo=m.OWNER+"/eaverse";scope=[repo,"@release","research-state-v1"]
        asset={"name":"paper-panel-000000000124-0001-"+pin+".json.gz","size":len(raw),
               "state":"uploaded","digest":"sha256:"+pin}
        def fetch(url,token):
            self.assertIsNone(token)
            return json.dumps({"assets":[asset]})
        self.assertEqual(m.verify_release_panel(repo,scope,pin,fetch,lambda *_:raw),"NATIVE_RELEASE_CONTENT_VERIFIED")
        self.assertEqual(m.verify_release_panel(repo,scope,pin,fetch,lambda *_:b"x"*len(raw)),"NATIVE_RELEASE_DIGEST_MISMATCH")
        self.assertEqual(m.verify_release_panel(repo,scope,pin,fetch,None),"NATIVE_RELEASE_PROOF_NOT_CHECKED")

if __name__=="__main__":unittest.main()
