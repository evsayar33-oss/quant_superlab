import csv,io,json,unittest
from datetime import date,datetime,timezone
from lab.membership_proxy_audit import audit,parse_community,parse_ivv,IVV_URL,COMMUNITY_API

SESSION=date(2026,12,11)
NOW=datetime(2026,12,14,11,tzinfo=timezone.utc)
ROSTER=["AAPL","BRK-B"]+[f"T{i}" for i in range(498)]

def encode(rows):
    s=io.StringIO();csv.writer(s).writerows(rows);return s.getvalue().encode()

def community():
    return encode([["date","tickers"],[str(SESSION),",".join(ROSTER)]])

def ivv(day="Dec 11, 2026"):
    return encode([["iShares Core S&P 500 ETF"],["Fund Holdings as of",day],
        ["Ticker","Type","Asset Class","Quantity"]]+[[t.replace("-"," "),"EQUITY","Equity","1"] for t in ROSTER]+[["SKYD/WS US","WARRANT","Equity","5"],["USD","CASH","Cash","10"]])

class MembershipProxyTests(unittest.TestCase):
    def test_exact_session_public_concordance_is_not_membership_receipt(self):
        def read(url,limit):
            return json.dumps({"sha":"a"*40}).encode() if url==COMMUNITY_API else ivv() if url==IVV_URL else community()
        out=audit(SESSION,["AAPL","BRK-B","NOTINDEX"],NOW,read)
        self.assertEqual(out["corroborated_count"],2)
        self.assertEqual(out["declared_unobserved_in_both_count"],1)
        self.assertFalse(out["official_membership_verified"])
        self.assertFalse(out["trade_authorized"])
        self.assertNotIn("members",out["sources"]["issuer_portfolio"])

    def test_stale_and_conflicting_rows_fail_closed(self):
        with self.assertRaises(ValueError):parse_ivv(ivv("Dec 10, 2026"),SESSION)
        with self.assertRaises(ValueError):parse_community(community(),date(2026,12,14))
        alternate=list(ROSTER);alternate[-1]="NEW"
        raw=encode([["date","tickers"],[str(SESSION),",".join(ROSTER)],[str(SESSION),",".join(alternate)]])
        with self.assertRaises(ValueError):parse_community(raw,SESSION)
