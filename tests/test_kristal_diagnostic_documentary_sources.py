import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / "docs/inventory"


class KristalDiagnosticDocumentarySourcesTests(unittest.TestCase):
    def setUp(self):
        self.registry = json.loads((INV / "documentary-sources.v1.json").read_text(encoding="utf-8"))
        rows = self.registry["observations"]
        self.rows = {row["catalog_identity"]: row for row in rows}
        self.assertEqual(len(rows), len(self.rows))

    def test_legacy_conformance_maps_only_to_kristaldiag(self):
        row = self.rows["Rejean-McCormick/LevelUpDiag-Kristal"]
        self.assertEqual(row["status"], "functional_view_consolidated")
        self.assertEqual(row["documentary_targets"], ["Rejean-McCormick/KristalDiag"])
        self.assertEqual(row["documentary_owner"], row["documentary_targets"][0])
        self.assertTrue(row["historical_predecessor"])
        self.assertIsNone(row["local_root"])
        self.assertFalse(row["git_origin_verified"])
        self.assertFalse(row["exact_revision_verified"])

    def test_navigation_has_separate_local_identity_without_authority(self):
        row = self.rows["LocalSnapshot/LevelUpDiag-Kristal-Navigation"]
        self.assertEqual(row["status"], "active")
        self.assertEqual(row["local_root"], r"C:\mycode\Kristal\LevelUpDiag-Kristal-Navigation")
        self.assertIsNone(row["github_identity"])
        self.assertFalse(row["git_origin_verified"])
        self.assertFalse(row["exact_revision_verified"])
        self.assertFalse(row["qualification_authority"])
        self.assertFalse(row["publication_authority"])
        self.assertEqual(set(row["diagnostic_targets"]), {"Rejean-McCormick/kristal-public", "Rejean-McCormick/Konstellation-Light"})
        self.assertEqual(row["source_evidence"]["suite_version"], "0.1.1")
        self.assertEqual(row["source_evidence"]["package_version"], "0.1.0")

    def test_canonical_identity_retained_without_new_roles(self):
        rows = json.loads((INV / "repositories.json").read_text(encoding="utf-8"))
        self.assertEqual(len(rows), 55)
        ids = {r["github_repo"]: r for r in rows}
        owner = self.rows["Rejean-McCormick/LevelUpDiag-Kristal"]
        self.assertEqual(ids[owner["documentary_owner"]]["local_root"], owner["owner_root"])
        self.assertNotIn("Rejean-McCormick/LevelUpDiag-Kristal", ids)
        self.assertNotIn("Rejean-McCormick/LevelUpDiag-Kristal-Navigation", ids)

    def test_source_provenance_and_reading_note(self):
        for key in ("Rejean-McCormick/LevelUpDiag-Kristal", "LocalSnapshot/LevelUpDiag-Kristal-Navigation"):
            row = self.rows[key]
            self.assertEqual(row["evidence_status"], "OBSERVED_SNAPSHOT")
            self.assertRegex(row["source_evidence"]["sha256"], r"^[0-9a-f]{64}$")
        note = (INV / "KRISTAL_DIAGNOSTICS.md").read_text(encoding="utf-8")
        self.assertIn("not a current local Git HEAD", note)
        self.assertIn("Doc Server's installed catalogue", note)


if __name__ == "__main__":
    unittest.main()
