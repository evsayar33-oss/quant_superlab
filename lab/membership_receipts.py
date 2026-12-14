"""Research-only intake of a dated, externally verified S&P 500 membership receipt.

An operator must pin the digest and approve the export rights independently.
Neither an ETF holdings list nor an undated/historical carry-forward is accepted.
This reader is intentionally separate from legacy validation and trade decisions.
"""
from __future__ import annotations

import argparse
import hashlib
import hmac
import json
import re
from datetime import date, datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
MAX_BYTES = 64 * 1024
SYMBOL = re.compile(r"[A-Z0-9][A-Z0-9.\-]{0,15}\Z")
SHA256 = re.compile(r"[0-9a-f]{64}\Z")
FORMAT = "SP500_EXACT_SESSION_CONSTITUENTS_V1"
CATEGORIES = {"INDEX_ADMINISTRATOR", "LICENSED_INDEX_CONSTITUENTS"}


def _stamp(value: str) -> datetime:
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.utcoffset() is None:
        raise ValueError("timestamp must include timezone")
    return parsed


def _unique_pairs(pairs):
    out = {}
    for key, value in pairs:
        if key in out:
            raise ValueError("duplicate receipt key")
        out[key] = value
    return out


def _symbols(values):
    if not isinstance(values, list) or not values:
        raise ValueError("empty or invalid ticker list")
    if any(not isinstance(s, str) or not SYMBOL.fullmatch(s) for s in values):
        raise ValueError("invalid ticker")
    normalized = [s.replace(".", "-") for s in values]
    if len(set(normalized)) != len(normalized):
        raise ValueError("ambiguous or duplicate ticker")
    return set(normalized)


def verify_receipt(payload: bytes, *, expected_sha256: str, expected_session: date,
                   decision_at: datetime, universe: list[str]) -> dict:
    if decision_at.utcoffset() is None:
        raise ValueError("decision must include timezone")
    if not payload or len(payload) > MAX_BYTES or not SHA256.fullmatch(expected_sha256):
        raise ValueError("missing or oversized membership receipt or unpinned digest")
    if not hmac.compare_digest(hashlib.sha256(payload).hexdigest(), expected_sha256):
        raise ValueError("membership receipt digest mismatch")
    record = json.loads(payload, object_pairs_hook=_unique_pairs)
    if not isinstance(record, dict) or record.get("schema") != FORMAT or record.get("index") != "SP500":
        raise ValueError("wrong membership format or index")
    if record.get("session") != expected_session.isoformat():
        raise ValueError("no membership snapshot for requested session")
    kind = record.get("provenance")
    source = urlsplit(record.get("source_url", ""))
    if kind not in CATEGORIES or source.scheme != "https" or not source.hostname or source.username:
        raise ValueError("invalid or proxy membership source")
    if kind == "INDEX_ADMINISTRATOR" and source.hostname not in ("www.spglobal.com", "press.spglobal.com"):
        raise ValueError("wrong administrator domain")
    published, acquired = (_stamp(record[k]) for k in ("published_at", "acquired_at"))
    if (published.astimezone(NY).date() < expected_session
            or published > acquired or acquired > decision_at
            or decision_at.astimezone(NY).date() > expected_session + timedelta(days=4)):
        raise ValueError("membership was not available at the prospective decision time")
    roster = _symbols(record.get("members"))
    if not 480 <= len(roster) <= 530:
        raise ValueError("partial or implausible index roster")
    requested = _symbols(universe)
    return {"session": expected_session.isoformat(),
            "member_symbols": sorted(roster & requested),
            "non_member_symbols": sorted(requested - roster),
            "source_kind": kind,
            "receipt_sha256": expected_sha256,
            "published_at": published.isoformat(), "acquired_at": acquired.isoformat(),
            "trade_authorized": False}


CANDIDATE_FORMAT = "SP500_EXACT_SESSION_CANDIDATE_MEMBERSHIP_V1"


def verify_candidate_receipt(payload: bytes, *, expected_sha256: str, expected_session: date,
                             decision_at: datetime, universe: list[str]) -> dict:
    """Verify every declared candidate, not an unnecessary full index roster.

    An independent trusted intake must attest each yes/no answer, its source
    and retention rights. Absence from a top-N or ETF list is not a no answer.
    This proves eligibility only for the frozen supplied universe.
    """
    from datetime import time
    if decision_at.utcoffset() is None:
        raise ValueError("timezone required")
    local = decision_at.astimezone(NY)
    if local.date() != expected_session or local.time() < time(9,30):
        raise ValueError("decision must be within the exact effective NY session date")
    if not payload or len(payload)>MAX_BYTES or not SHA256.fullmatch(expected_sha256):
        raise ValueError("missing or oversized candidate receipt or unpinned digest")
    if not hmac.compare_digest(hashlib.sha256(payload).hexdigest(),expected_sha256):
        raise ValueError("candidate receipt digest mismatch")
    record=json.loads(payload,object_pairs_hook=_unique_pairs)
    requested=_symbols(universe)
    if (not isinstance(record,dict) or record.get("schema")!=CANDIDATE_FORMAT
            or record.get("index")!="SP500" or record.get("session")!=expected_session.isoformat()
            or record.get("retention_approved") is not True
            or record.get("complete_for_declared_universe") is not True
            or _symbols(record.get("declared_universe"))!=requested):
        raise ValueError("candidate universe, session, or rights not verified")
    rows=record.get("answers")
    if not isinstance(rows,list) or len(rows)!=len(requested):
        raise ValueError("missing candidate answers")
    answers={}
    for row in rows:
        if not isinstance(row,dict) or not isinstance(row.get("symbol"),str):
            raise ValueError("invalid candidate answer")
        symbol=next(iter(_symbols([row["symbol"]])))
        if symbol not in requested or symbol in answers or type(row.get("member")) is not bool:
            raise ValueError("duplicate, extra, or unresolved candidate")
        kind=row.get("provenance")
        u=urlsplit(row.get("source_url",""))
        if (kind not in CATEGORIES or u.scheme!="https" or not u.hostname or u.username or u.password
                or u.port not in (None,443) or
                (kind=="INDEX_ADMINISTRATOR" and u.hostname not in ("www.spglobal.com","press.spglobal.com"))
                or not SHA256.fullmatch(str(row.get("source_sha256","")))
                or row.get("basis")!="EXPLICIT_INDEX_MEMBERSHIP_ANSWER"):
            raise ValueError("unverified candidate source or proxy")
        published,acquired=(_stamp(row[k]) for k in ("published_at","acquired_at"))
        if (row.get("effective_session")!=expected_session.isoformat()
                or published.astimezone(NY).date()!=expected_session
                or not published<=acquired<=decision_at):
            raise ValueError("candidate answer unavailable at decision time")
        answers[symbol]=row["member"]
    if set(answers)!=requested:
        raise ValueError("incomplete declared candidate universe")
    return {"session":expected_session.isoformat(),"index":"SP500",
            "member_symbols":sorted(s for s,v in answers.items() if v),
            "non_member_symbols":sorted(s for s,v in answers.items() if not v),
            "declared_universe_count":len(requested),"full_index_roster_verified":False,
            "receipt_sha256":expected_sha256,"scope":"EXACT_DECLARED_CANDIDATE_ELIGIBILITY_ONLY",
            "research_only":True,"trade_authorized":False}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--receipt", type=Path)
    source.add_argument("--candidate-receipt", type=Path, help="Independently pinned explicit yes/no answers for the declared basket")
    source.add_argument("--ledger", type=Path, help="Independently pinned official baseline and changes")
    parser.add_argument("--sha256", required=True, help="Independently pinned SHA-256")
    parser.add_argument("--session", type=date.fromisoformat, required=True)
    parser.add_argument("--decision-at", type=_stamp, required=True)
    parser.add_argument("--symbol", action="append", required=True)
    args = parser.parse_args()
    if args.ledger:
        from lab import membership_ledger
        with args.ledger.open("rb") as fp:
            raw = fp.read(membership_ledger.MAX_BYTES + 1)
        verified = membership_ledger.verify(raw, expected_sha256=args.sha256, index="SP500",
                                            session=args.session, decision_at=args.decision_at,
                                            universe=args.symbol)
    elif args.candidate_receipt:
        with args.candidate_receipt.open("rb") as fp:
            raw=fp.read(MAX_BYTES+1)
        verified=verify_candidate_receipt(raw,expected_sha256=args.sha256,expected_session=args.session,
                                          decision_at=args.decision_at,universe=args.symbol)
    else:
        with args.receipt.open("rb") as fp:
            raw = fp.read(MAX_BYTES + 1)
        verified = verify_receipt(raw, expected_sha256=args.sha256, expected_session=args.session,
                                  decision_at=args.decision_at, universe=args.symbol)
    print(json.dumps(verified, sort_keys=True))


if __name__ == "__main__":
    main()
