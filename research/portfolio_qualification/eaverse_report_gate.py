"""Common independent Eaverse report passport and cohort arithmetic. No approval."""
import argparse
import json
import math
from pathlib import Path
from . import gate, eaverse_bridge, eaverse_coverage

SCHEMA="QS.eaverse.report_gate.v3"
REPORTS={
 "eaverse.early_flow_hourly.v1":"results",
 "eaverse.extended_flow.v7.1":"results",
 "eaverse.intraday_joint.v1":"attempts",
 "eaverse.pit_replay_result.v1":"discoveries",
 "eaverse.causal_discovery_queue.v8":"designs",
 "eaverse.pit_integrity_audit.v9":"results",
 "eaverse.equity_source_assurance.v1":"sources",
 "eaverse.cross_venue_reference.v1":"sources",
 "eaverse.v7.aligned_empirical_trials.v1":None,
 "QS.mesh.design_queue.v1":"designs",
 "QS.mesh.research_design_study.v1":None,
}
digest=eaverse_coverage.digest

def review_report(report, *, label=None):
    schema=report.get("schema")
    key=REPORTS.get(schema)
    registered=schema in REPORTS
    records=report.get(key,[]) if key else []
    if isinstance(records,dict):
        records=[{"source_name":k,"record":v} for k,v in records.items()]
    if not isinstance(records,list):
        raise ValueError("BAD_REPORT_RECORDS")
    if not records:
        records=[{"report_only":True,"label":label or schema}]
    source=digest(report)
    intraday=None
    if schema=="eaverse.intraday_joint.v1":
        intraday=review_intraday(report)
    policy=report.get("policy") or {"schema":schema,"report_type":label}
    receipts=[]
    for row in records:
        if not isinstance(row,dict):
            raise ValueError("BAD_REPORT_ROW")
        for flag in ("paper_eligible","live_allowed","live_authorized","trade_authorized","paper_approved"):
            if row.get(flag) is True or report.get(flag) is True:
                raise ValueError("UNAUTHORIZED_PROMOTION_IN_SOURCE_REPORT")
        passport={"source_repository":eaverse_coverage.REPO,
                  "hypothesis_id":str(row.get("id") or digest(row)),
                  "strategy_definition":json.dumps(row.get("spec",row),sort_keys=True),
                  "methodology_sha256":digest(policy),"source_evidence_sha256":source,
                  "benchmark":"not independently verified","read_only_research":True}
        receipts.append({"id":passport["hypothesis_id"],"gate":gate.review(passport)})
    return {"schema":SCHEMA,"source_schema":schema,"source_sha256":source,
            "registered_schema":registered,"classification":"KNOWN_SCHEMA_BLOCKED" if registered else "UNMAPPED_REPORT_BLOCKED",
            "records":receipts,"intraday_arithmetic":intraday,"central_lab_accept":False,"paper_approved":False,"live_allowed":False}

def review_intraday(report):
    """Recompute the four exact return paths; no historical admission."""
    if report.get("sha256")!=digest({k:v for k,v in report.items() if k!="sha256"}):
        raise ValueError("INTRADAY_REPORT_HASH")
    if report.get("venue")!="BINANCE_SPOT" or report.get("historical_only") is not True or report.get("spot_long_only") is not True:
        raise ValueError("INTRADAY_SOURCE_SCOPE")
    paths=0;identities=set()
    for row in report["attempts"]:
        spec=row["spec"]
        if row["id"]!=digest([report["schema"],spec]) or spec["frame"]!=row["frame"] or spec["direction"]!="long":
            raise ValueError("INTRADAY_DESIGN_ID")
        key=(row["frame"],row["lane"],row["rank"])
        if key in identities:raise ValueError("INTRADAY_DUPLICATE_RANK")
        identities.add(key)
        if row["status"]!="evaluated_descriptive":
            if "folds" in row:raise ValueError("INTRADAY_UNEVALUATED_PATH")
            continue
        folds=row["folds"]
        for name in ("discovery","validation"):
            f=folds[name]
            for p,m in (("returns","metrics"),("matched_control_returns","matched_control_metrics")):
                values=f[p]
                if not values or any(not math.isfinite(x) or x < -1 for x in values):
                    raise ValueError("INTRADAY_BAD_RETURN_PATH")
                net=math.prod(1+x for x in values)-1
                if not math.isclose(net,f[m]["net"],rel_tol=1e-8,abs_tol=1e-8):
                    raise ValueError("INTRADAY_PATH_NET")
                paths+=1
            if not math.isclose(f["metrics"]["net"]-f["matched_control_metrics"]["net"],f["excess_net"],rel_tol=1e-8,abs_tol=1e-8):
                raise ValueError("INTRADAY_CONTROL_DELTA")
        if folds["discovery"]["through_utc"]>=folds["validation"]["from_utc"]:raise ValueError("INTRADAY_FOLD_OVERLAP")
    return {"paths_reproduced":paths,"rank_receipts":len(identities),"paper_approved":False,"live_allowed":False}

def review_cohort(cohort, *, with_robustness=False):
    panel=cohort["panel"]
    if panel["sha256"]!=digest({k:v for k,v in panel.items() if k!="sha256"}):
        raise ValueError("COHORT_HASH_MISMATCH")
    dates,ids,values,train=panel["dates"],panel["ids"],panel["returns"],panel["train_weeks"]
    if len(dates)!=len(values) or dates!=sorted(set(dates)) or len(ids)!=len(set(ids)) or len(ids)<2:
        raise ValueError("COHORT_ALIGNMENT")
    if not 0<train<len(dates) or any(len(row)!=len(ids) or any(not math.isfinite(x) or x < -1 for x in row) for row in values):
        raise ValueError("COHORT_PATH")
    selected=max(range(len(ids)),key=lambda i:eaverse_bridge._sharpe([row[i] for row in values[:train]]))
    if ids[selected]!=cohort["selected_id"]:
        raise ValueError("COHORT_SELECTION_MISMATCH")
    pbo=eaverse_bridge.reproduce_pbo(values)
    dsr=eaverse_bridge.reproduce_dsr(values,selected,train,cohort["trial_count"])
    pbo_roundoff=None
    if (None if pbo is None else pbo["pbo"])!=cohort["pbo"]:
        if pbo is None or cohort["pbo"] is None:
            raise ValueError("COHORT_PBO_MISMATCH")
        try:
            pbo_roundoff=eaverse_bridge.diagnose_legacy_pbo_roundoff(values,cohort["pbo"])
        except ImportError as exc:
            raise ValueError("COHORT_PBO_MISMATCH_NUMERICAL_RUNTIME_UNAVAILABLE") from exc
        if pbo_roundoff['independent_python_pbo']!=pbo['pbo']:
            raise ValueError('COHORT_PBO_MISMATCH')
    if (dsr is None)!=(cohort["dsr"] is None) or (dsr is not None and abs(dsr-cohort["dsr"])>1e-6):
        raise ValueError("COHORT_DSR_MISMATCH")
    passport={"source_repository":eaverse_coverage.REPO,"hypothesis_id":cohort["selected_id"],
              "strategy_definition":json.dumps(cohort["selected_spec"],sort_keys=True),
              "methodology_sha256":cohort["methodology_sha256"],"source_evidence_sha256":panel["sha256"],
              "benchmark":"cash only; not independently matched","read_only_research":True}
    from . import robustness
    diagnostics=robustness.review(values[train:],selected,panel["sha256"]) if with_robustness else None
    return {"pbo":pbo,"pbo_numerical_diagnostic":pbo_roundoff,"dsr":dsr,"robustness":diagnostics,"gate":gate.review(passport),"independent_arithmetic":True,
            "central_lab_accept":False,"paper_approved":False,"live_allowed":False}

def main():
    p=argparse.ArgumentParser()
    p.add_argument("--input",type=Path,required=True)
    p.add_argument("--out",type=Path,required=True)
    a=p.parse_args()
    if a.input.stat().st_size>32*1024*1024:
        raise ValueError("REPORT_LIMIT")
    result=review_report(json.loads(a.input.read_text()),label=a.input.name)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(result,sort_keys=True,allow_nan=False))
    print(result["classification"],len(result["records"]))

if __name__=="__main__":
    main()
