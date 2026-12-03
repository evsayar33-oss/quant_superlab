import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
import unittest
from unittest.mock import patch

from lab import full_grid as grid
from lab import full_grid_coverage_audit as coverage


class ReceiptAudit(unittest.TestCase):
    def fixtures(self, root, *, visited=2):
        cfg = {"universe": "test", "timeframe": "4h", "side": "long"}
        cat = grid.build_catalog(cfg, ["TEST"], rule_registry={"X": SimpleNamespace(grid={"a": [1, 2]})},
                                 execution="unchanged")
        identity = grid.digest(cat)
        latest = root / "4h" / "long"
        folder = latest / identity
        grid.atomic(folder / "catalog.json", {"catalog": cat, "catalog_id": identity})
        grid.atomic(latest / "latest.json", {"catalog_id": identity, "total_catalog": str(grid.count(cat)),
                    "distinct_rank_positions_visited": visited, "status_by_asset": {"TEST": "OBSERVED"}})
        return folder, identity

    def write(self, folder, identity, name, rows):
        with (folder / f"receipts-{name}.jsonl").open("w") as stream:
            for checked, pos, p in rows:
                row = {"catalog_id": identity, "asset": "TEST", "position": pos,
                       "checked_utc": checked, "result": p}
                stream.write(grid.canonical({**row, "receipt_sha256": grid.digest(row)}) + "\n")

    def test_retries_are_not_unique_and_forward_requires_exposure(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder, identity = self.fixtures(root)
            active = {"status": "MEASURED_DESCRIPTIVE", "active_bars": 4, "net_return": -0.02}
            pending = {"status": "WAITING_FUTURE_BARS"}
            self.write(folder, identity, "001", [("1", 0, {"retrospective": active, "forward": pending}),
                                                ("1", 1, {"status": "WAITING_OR_NATIVE_ERROR"})])
            self.write(folder, identity, "002", [("2", 0, {"retrospective": active, "forward": active})])
            result = coverage.audit(root, expected_scopes=["4h/long"])
            self.assertEqual(result["verification"], "COMPLETE_ACTIVE_CATALOGS")
            self.assertEqual(result["verified_distinct"], 2)
            self.assertEqual(result["scopes"][0]["verified_receipts"], 3)
            self.assertEqual(result["forward_with_exposure"], 1)
            self.assertEqual(result["scopes"][0]["forward"]["WAITING_OR_NATIVE_ERROR"], 1)
            self.assertFalse(result["live_allowed"])

    def test_missing_and_capped_are_never_reported_complete(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder, identity = self.fixtures(root, visited=1)
            self.write(folder, identity, "001", [("1", 0, {"status": "WAITING_FUTURE_BARS"})])
            with patch.object(coverage, "MAX_BYTES", 1):
                result = coverage.audit(root, expected_scopes=["4h/long", "1d/short"])
            self.assertEqual(result["verification"], "PARTIAL_OR_MISSING")
            self.assertEqual(result["missing_scopes"], ["1d/short"])
            self.assertEqual(result["scopes"][0]["verification"], "PARTIAL_BUDGET")

    def test_tampering_is_not_silently_counted(self):
        with TemporaryDirectory() as tmp:
            root = Path(tmp)
            folder, identity = self.fixtures(root, visited=1)
            self.write(folder, identity, "001", [("1", 0, {"status": "WAITING_FUTURE_BARS"})])
            path = next(folder.glob("receipts-*"))
            path.write_text(path.read_text().replace("WAITING_FUTURE_BARS", "NO_ENTRY_EVIDENCE"))
            with self.assertRaisesRegex(ValueError, "digest mismatch"):
                coverage.audit(root)
