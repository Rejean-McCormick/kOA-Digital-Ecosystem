"""Reader navigation and dated documentary observation do not create authority."""
import importlib.util
import json
import re
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SPEC = importlib.util.spec_from_file_location("render_ecosystem_guide", ROOT / "scripts/render_ecosystem_guide.py")
MODULE = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(MODULE)


class EcosystemGuideTests(unittest.TestCase):
    def test_navigator_matches_existing_registers(self):
        guide = (ROOT / MODULE.OUTPUT).read_text(encoding="utf-8")
        self.assertEqual(guide, MODULE.render(ROOT))
        extra = MODULE.load(ROOT, "docs/inventory/additional-repositories.v1.json")
        rows = [r["github_repo"] for r in MODULE.load(ROOT, "docs/inventory/repositories.json") + extra["repositories"] + MODULE.load(ROOT, "docs/inventory/companion-tools.v1.json")["repositories"]]
        rows += [r["id"] for r in extra["local_snapshot_repositories"]]
        policy = MODULE.load(ROOT, "docs/inventory/documentary-sources.v1.json")
        archived = {x["catalog_identity"].casefold() for x in policy["observations"]
                    if x["status"] == "archived"}
        retired = {n for n in rows if n.casefold() in archived}
        self.assertEqual(retired, {"Rejean-McCormick/MediKristal",
                                   "Rejean-McCormick/MediKristal-LevelUpDiag-"})
        for name in rows:
            visible = any(f"[{name}]" in line or f"`{name}`" in line
                          for line in guide.splitlines())
            self.assertEqual(visible, name not in retired, name)
        self.assertEqual(len(rows), len(set(s.casefold() for s in rows)))
        self.assertNotRegex(guide, r"[A-Za-z]:\\\\")
        self.assertIn("[repository navigator](portfolio.md)", (ROOT / "docs/guide/README.md").read_text(encoding="utf-8"))

    def test_dated_export_is_partial_and_not_qualification(self):
        ledger = json.loads((ROOT / "docs/inventory/documentary-landscape-observation-2026-12-21.v1.json").read_text(encoding="utf-8"))
        archive = ledger["archive"]
        self.assertEqual(archive["status"], "PARTIAL")
        self.assertEqual(archive["document_files"] + archive["wiki_pages"], archive["files_included"])
        self.assertEqual(archive["manifest_files_verified"], archive["files_included"])
        scope = ledger["c0_declared_code_scope"]
        self.assertEqual(sum(v for k, v in scope.items() if k != "total"), scope["total"])
        comparison = ledger["comparison"]
        self.assertEqual(scope["total"] - len(comparison["registered_code_identities_absent_from_export"]) + len(comparison["documentary_only_entries_outside_code_scope"]), archive["projects_selected"])
        for key in ("owner_git_revisions_verified_from_export", "qualification_authority", "publication_authority"):
            self.assertIs(ledger[key], False)
        for source in ledger["selected_documentary_sources"]:
            self.assertRegex(source["sha256"], r"^[a-f0-9]{64}$")
            self.assertGreater(source["bytes"], 0)
            self.assertEqual(source["classification"], "OBSERVED_DOCUMENTARY_SNAPSHOT")


if __name__ == "__main__":
    unittest.main()
