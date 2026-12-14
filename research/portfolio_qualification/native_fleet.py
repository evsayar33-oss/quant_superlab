"""Verify compact native summaries without claiming independent outcome validation."""
import hashlib
import json
from datetime import datetime
from collections import Counter

SCANNERS={"bist_scanner":"FSI_BIST_1","US_SCANNER":"FSI_US_1"}

def stamp(v):
    try:
        d=datetime.fromisoformat(v.replace("Z","+00:00"))
        return d.isoformat() if d.utcoffset() is not None else None
    except (AttributeError,TypeError,ValueError):
        return None

def summarize(repo,e,identities):
    out={"status":"NATIVE_SUMMARY_UNAVAILABLE_OR_INVALID","source_summary_verified":False,
         "validated_alpha":False,"automatic_promotion":False,"trade_authorized":False}
    latest=e.get("latest")
    if not isinstance(latest,dict) or latest.get("research_only") is not True or latest.get("trade_authorized") is not False:
        return out
    if repo in SCANNERS:
        cp=e.get("checkpoint",{})
        if (not isinstance(cp,dict) or latest.get("schema")!=SCANNERS[repo] or latest.get("research_scope")!="FUNDAMENTAL_ONLY"
                or cp.get("schema")!="fsi.checkpoint.v1" or not identities.get("latest")
                or cp.get("latest")!=identities["latest"] or not stamp(latest.get("asof"))):
            return out
        counts={k:latest.get(k) for k in ("historical_issuers","historical_shocks","historical_nonshocks","pending","fundamental_ever","price_ever")}
        out.update(status="NATIVE_FUNDAMENTAL_SUMMARY_BYTES_MATCH_CHECKPOINT",source_summary_verified=True,
                   observed_at=stamp(latest["asof"]),counts=counts,full_checkpoint_restored=False,
                   receipt_replayed=False,source_scope="FUNDAMENTAL_ONLY",
                   discovery_unique_recipes=latest.get("discovery",{}).get("unique_recipes"),
                   synthesis_evaluations=latest.get("motor_synthesis",{}).get("observed_rule_evaluations"),
                   exit_policy_count=latest.get("exit_research",{}).get("policy_count"))
    elif repo=="temel_islem":
        raw={k:v for k,v in latest.items() if k!="sha256"}
        checksum=hashlib.sha256(json.dumps(raw,sort_keys=True,ensure_ascii=False,separators=(",",":"),allow_nan=False).encode()).hexdigest()
        coverage=e.get("coverage",{})
        if not isinstance(coverage,dict):return out
        observed_at=stamp(coverage.get("observed_at"))
        candidates=latest.get("candidates")
        if (latest.get("schema")!="temel-islem.prospective.v1" or latest.get("kind")!="latest"
                or latest.get("sha256")!=checksum or latest.get("paper_approved") is not False
                or latest.get("direction_authorized") is not False or not observed_at or not isinstance(candidates,dict)
                or any(not isinstance(x,dict) for x in candidates.values())):
            return out
        out.update(status="NATIVE_PROSPECTIVE_SUMMARY_CHECKSUM_MATCH",source_summary_verified=True,
                   observed_at=observed_at,review_asof=latest.get("as_of_utc"),registered=len(candidates),
                   candidate_statuses=dict(Counter(x.get("status","UNKNOWN") for x in candidates.values())),
                   checkpoint_count=latest.get("checkpoint_count"),backlog_due=latest.get("backlog_due"),
                   receipt_replayed=False)
    return out
