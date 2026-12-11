import json
import os
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

from research.h121 import lifecycle


class SourceLifecycleTests(unittest.TestCase):
    def metadata(self, archived):
        def fetch(url):
            self.assertEqual(url, f"https://api.github.com/repos/{lifecycle.SOURCE}")
            return json.dumps({"full_name": lifecycle.SOURCE, "archived": archived})
        return fetch

    def test_explicit_active_and_archived(self):
        self.assertEqual(lifecycle.source_lifecycle(self.metadata(False)), "ACTIVE")
        self.assertEqual(lifecycle.source_lifecycle(self.metadata(True)), "ARCHIVED_RETIRED")

    def test_invalid_or_unrelated_metadata_never_activates(self):
        for body in ({"full_name": lifecycle.SOURCE}, {"full_name": "other/repo", "archived": False},
                     {"full_name": lifecycle.SOURCE, "archived": "false"}, []):
            with self.subTest(body=body), self.assertRaisesRegex(ValueError, "LIFECYCLE_UNVERIFIED"):
                lifecycle.source_lifecycle(lambda _: json.dumps(body))

    def test_archived_cli_writes_only_skip_receipt(self):
        with tempfile.TemporaryDirectory() as root:
            output, summary = Path(root) / "output", Path(root) / "summary"
            with patch.dict(os.environ, {"GITHUB_OUTPUT": str(output), "GITHUB_STEP_SUMMARY": str(summary)}):
                with patch.object(lifecycle, "source_lifecycle", return_value="ARCHIVED_RETIRED"):
                    lifecycle.main()
            self.assertEqual(output.read_text(), "status=ARCHIVED_RETIRED\n")
            self.assertIn("evidence publication and alerts skipped", summary.read_text())

    def test_workflow_observer_requires_positive_active_check(self):
        workflow = (Path(__file__).resolve().parents[2] / ".github/workflows/h121.yml").read_text()
        observer = workflow.split("  source_observer:\n", 1)[1]
        self.assertIn("needs.contracts.outputs.source_status == 'ACTIVE'", observer.split("steps:", 1)[0])
        self.assertIn("source_status: ${{ steps.lifecycle.outputs.status }}", workflow)
        self.assertIn("run: python -m research.h121.lifecycle", workflow)


if __name__ == "__main__":
    unittest.main()
