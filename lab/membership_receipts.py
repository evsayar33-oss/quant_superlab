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


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    source = parser.add_mutually_exclusive_group(required=True)
    source.add_argument("--receipt", type=Path)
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
    else:
        with args.receipt.open("rb") as fp:
            raw = fp.read(MAX_BYTES + 1)
        verified = verify_receipt(raw, expected_sha256=args.sha256, expected_session=args.session,
                                  decision_at=args.decision_at, universe=args.symbol)
    print(json.dumps(verified, sort_keys=True))


if __name__ == "__main__":
    main()
