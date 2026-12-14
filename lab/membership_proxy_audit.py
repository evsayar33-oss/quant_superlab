"""Public exact-date membership PROXY concordance, never official index intake.

Do not retain or redistribute the source rosters. A community reconstruction
and the actual portfolio of an index-tracking ETF are different observations,
not a verified full index roster or an attestation of independent upstream.
"""
import argparse
import csv
import hashlib
import io
import json
import re
from datetime import date,datetime,timedelta,timezone
from pathlib import Path
from urllib.request import Request,urlopen
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

COMMUNITY_REPO="chinobing/historical_sp500_constituents"
COMMUNITY_API=f"https://api.github.com/repos/{COMMUNITY_REPO}/commits/main"
IVV_URL="https://www.ishares.com/us/products/239726/ishares-core-sp-500-etf/latest-holdings.csv"
MAX_CSV=12*1024*1024
NY=ZoneInfo("America/New_York")

def read(url,limit):
    with urlopen(Request(url,headers={"User-Agent":"quant-superlab research-source-audit/1.0"}),timeout=30) as f:
        final=urlsplit(f.geturl())
        if final.scheme!="https" or final.hostname not in ("api.github.com","raw.githubusercontent.com","www.ishares.com"):
            raise ValueError("unapproved redirected source")
        raw=f.read(limit+1)
    if not raw or len(raw)>limit:raise ValueError("source response size")
    return raw

def symbol(value):
    s=value.strip().upper().replace(".","-").replace(" ","-")
    if not re.fullmatch(r"[A-Z0-9][A-Z0-9-]{0,15}",s):raise ValueError("invalid ticker")
    return s

def roster(values):
    out=[symbol(x) for x in values]
    if len(set(out))!=len(out) or not 480<=len(out)<=530:raise ValueError("duplicate or incomplete roster")
    return set(out)

def parse_community(raw,session):
    matches=[]
    for row in csv.DictReader(io.StringIO(raw.decode("utf-8-sig"))):
        if row.get("date")==session.isoformat():
            matches.append(roster(row["tickers"].split(",")))
    if not matches or any(x!=matches[0] for x in matches):
        raise ValueError("missing or ambiguous exact-date community snapshot")
    return matches[0]

def parse_ivv(raw,session):
    rows=list(csv.reader(io.StringIO(raw.decode("utf-8-sig"))))
    if not rows or rows[0][0].strip()!="iShares Core S&P 500 ETF":raise ValueError("wrong fund")
    stamps=[datetime.strptime(r[1],"%b %d, %Y").date() for r in rows[:12]
            if len(r)>1 and r[0].strip()=="Fund Holdings as of"]
    if stamps!=[session]:raise ValueError("ETF holdings date differs from requested session")
    headers=[i for i,r in enumerate(rows[:15]) if all(k in r for k in ("Ticker","Type","Asset Class","Quantity"))]
    if len(headers)!=1:raise ValueError("holdings schema")
    idx=headers[0];head=rows[idx]
    t,typ,c,q=(head.index(k) for k in ("Ticker","Type","Asset Class","Quantity"))
    members=[]
    for row in rows[idx+1:]:
        if len(row)<=max(t,typ,c,q) or row[c].strip()!="Equity" or row[typ].strip()!="EQUITY":continue
        if float(row[q].replace(",",""))>0:members.append(row[t])
    return roster(members)

def last_closed_session(now):
    import exchange_calendars as xcals
    import pandas as pd
    if now.utcoffset() is None:raise ValueError("timezone required")
    local=now.astimezone(NY).date()
    cal=xcals.get_calendar("XNYS",start=str(local-timedelta(days=14)),end=str(local+timedelta(days=7)))
    closes=pd.to_datetime(cal.schedule["close"],utc=True)
    prior=[d.date() for d,close in zip(cal.schedule.index,closes,strict=True) if close<=pd.Timestamp(now)]
    if not prior:raise ValueError("no completed NYSE session")
    return max(prior)

def audit(session,universe,now,reader=read):
    requested={symbol(t) for t in universe}
    result={"schema":"QS.H005.public-proxy-concordance.v1","session":session.isoformat(),
            "observed_at":now.isoformat(),"declared_candidate_count":len(requested),
            "research_only":True,"trade_authorized":False,"official_membership_verified":False,
            "independent_upstream_proven":False,"raw_rosters_retained":False,
            "sources":{},"status":"SOURCE_UNAVAILABLE"}
    sets={}
    try:
        commit=json.loads(reader(COMMUNITY_API,256*1024))["sha"]
        if not re.fullmatch(r"[a-f0-9]{40}",commit):raise ValueError("untrusted commit")
        url=f"https://raw.githubusercontent.com/{COMMUNITY_REPO}/{commit}/sp_500_historical_components.csv"
        raw=reader(url,MAX_CSV);members=parse_community(raw,session)
        sets["community"]=members
        result["sources"]["community"]={"status":"OBSERVED_EXACT_DATE","source_url":url,"commit":commit,
            "sha256":hashlib.sha256(raw).hexdigest(),"count":len(members),
            "declared_matches":len(requested&members),"source_scope":"WIKIPEDIA_DERIVED_RECONSTRUCTION"}
    except (OSError,ValueError,KeyError,TypeError,UnicodeError,csv.Error) as exc:
        result["sources"]["community"]={"status":"UNAVAILABLE","reason":type(exc).__name__+": "+str(exc)[:160]}
    try:
        raw=reader(IVV_URL,MAX_CSV);members=parse_ivv(raw,session)
        sets["issuer_portfolio"]=members
        result["sources"]["issuer_portfolio"]={"status":"OBSERVED_EXACT_DATE","source_url":IVV_URL,
            "sha256":hashlib.sha256(raw).hexdigest(),"count":len(members),
            "declared_matches":len(requested&members),"source_scope":"ETF_ACTUAL_EQUITY_HOLDINGS_NOT_INDEX"}
    except (OSError,ValueError,KeyError,TypeError,UnicodeError,csv.Error) as exc:
        result["sources"]["issuer_portfolio"]={"status":"UNAVAILABLE","reason":type(exc).__name__+": "+str(exc)[:160]}
    if len(sets)==2:
        a,b=sets["community"],sets["issuer_portfolio"]
        agreed=len(requested&a&b)
        result.update(status="ALL_DECLARED_CANDIDATES_CORROBORATED_PROXY_ONLY" if agreed==len(requested) else "DECLARED_CANDIDATE_PROXY_GAPS",
            corroborated_count=agreed,declared_disagreement_count=len(requested&(a^b)),
            declared_unobserved_in_both_count=len(requested-(a|b)),full_roster_symmetric_difference_count=len(a^b))
    return result

def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--out",type=Path,required=True)
    parser.add_argument("--require-comparable",action="store_true")
    args=parser.parse_args()
    from lab.shadow_daily import SEED_UNIVERSE
    now=datetime.now(timezone.utc)
    result=audit(last_closed_session(now),SEED_UNIVERSE["tickers"],now)
    args.out.parent.mkdir(parents=True,exist_ok=True)
    args.out.write_text(json.dumps(result,sort_keys=True,indent=2)+"\n")
    print("H005_PUBLIC_PROXY "+json.dumps(result,sort_keys=True),flush=True)
    if args.require_comparable and "corroborated_count" not in result:raise SystemExit(1)

if __name__=="__main__":main()
