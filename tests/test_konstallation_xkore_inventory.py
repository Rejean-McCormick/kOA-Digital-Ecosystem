"""XKore reported checkout declaration; no remote, code capture or port allocation inferred."""
import json
import unittest
from pathlib import Path, PureWindowsPath
import sys

ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / "docs/inventory"
sys.path.insert(0, str(ROOT / "scripts"))
from render_repository_inventory import render
from dev_ports import validate


def load(path):
    return json.loads(path.read_text(encoding="utf-8"))


class XKoreInventoryTests(unittest.TestCase):
    def setUp(self):
        self.base = load(INV / "repositories.json")
        self.extra = load(INV / "additional-repositories.v1.json")
        self.row = next(r for r in self.extra["repositories"] if r.get("id") == "konstallation-xkore")

    def test_operator_paths_and_inferred_namespace(self):
        self.assertEqual(self.row["local_root"], r"C:\mycode\Konstellation\Konstallation-XKore")
        self.assertEqual(self.row["wiki"]["local_root"], r"C:\mycode\Konstellation\Konstallation-XKore.wiki")
        self.assertEqual(self.row["github_repo"], "Rejean-McCormick/Konstallation-XKore")
        self.assertEqual(self.row["github_identity_status"], "INFERRED_CANDIDATE_UNVERIFIED")
        self.assertEqual(self.row["wiki"]["github_identity_status"], "INFERRED_CANDIDATE_UNVERIFIED")
        self.assertIs(self.row["github_existence_operator_reported"], True)
        self.assertEqual(self.row["scope"], "UNKNOWN")
        for key in ("github_identity_verified", "selectable", "code_capture_authority",
                    "git_operation_authority", "publication_authority", "qualification_authority"):
            self.assertIs(self.row[key], False)
        self.assertEqual(self.row["local_path_observation"]["status"], "USER_DECIDED")
        self.assertEqual(self.row["local_path_observation"]["git_head"], "UNKNOWN")
        self.assertIs(self.row["local_path_observation"]["local_origin_verified"], False)
        self.assertIs(self.row["local_path_observation"]["exact_revision_verified"], False)
        self.assertIs(self.row["wiki"]["local_origin_verified"], False)

    def test_existing_reader_and_wiki_as_associated_checkout(self):
        self.assertEqual(len(self.base), 55)
        original = next(r for r in self.base if r["github_repo"] == "Rejean-McCormick/Konstellation")
        self.assertEqual(original["local_root"], r"C:\mycode\Konstellation\Konstellation")
        rows = self.base + self.extra["repositories"] + self.extra["supplemental_git_checkouts"]
        names = [r["github_repo"].casefold() for r in rows]
        self.assertEqual(names.count(self.row["github_repo"].casefold()), 1)
        self.assertNotIn(self.row["github_repo"].casefold() + ".wiki", names)
        declared_roots = [PureWindowsPath(r["local_root"]) for r in rows]
        self.assertEqual(declared_roots.count(PureWindowsPath(self.row["local_root"])), 1)
        self.assertNotIn(PureWindowsPath(self.row["wiki"]["local_root"]), declared_roots)

    def test_render_without_activating_guessed_remote(self):
        content = render(ROOT)
        self.assertIn("Rejean-McCormick/Konstallation-XKore` (candidate; remote unverified)", content)
        self.assertIn(self.row["local_root"], content)
        self.assertIn(self.row["wiki"]["local_root"], content)
        self.assertNotIn("(" + self.row["github_url"] + ")", content)
        self.assertNotIn("(" + self.row["wiki"]["github_url"] + ")", content)
        self.assertIn("nonselectable; operator-reported local roots", content)

    def test_dated_evidence_and_current_navigation(self):
        ledger = ROOT / self.row["source_observation"]["ledger"]
        observation = load(ledger)
        self.assertEqual(observation["identity"]["id"], self.row["id"])
        self.assertEqual(observation["operator_declared_local_roots"]["application"], self.row["local_root"])
        self.assertEqual(observation["operator_declared_local_roots"]["wiki"], self.row["wiki"]["local_root"])
        self.assertTrue(observation["identity"]["github_exists_reported"])
        self.assertFalse(observation["identity"]["github_identity_verified"])
        self.assertFalse(observation["authority"]["selectable"])
        self.assertTrue((ROOT / observation["coordination_note"]).is_file())
        guide = (ROOT / "docs/guide/portfolio.md").read_text(encoding="utf-8")
        self.assertIn("101 declared historical/current roots; 98 selectable roots.", guide)
        self.assertIn("Not enrolled for code capture.", guide)
        self.assertNotIn(self.row["local_root"], guide)
        self.assertNotIn("(" + self.row["github_url"] + ")", guide)

    def test_source_default_ports_not_allocated(self):
        data = load(ROOT / "config/local-dev-ports.v1.json")
        self.assertEqual(validate(data), [])
        allocated = {r["port"] for r in data["services"]}
        rows = {r["system"]: r for r in data["unresolved_observations"]}
        for id_, port in (("konstallation-xkore-app", 4331), ("konstallation-xkore-dev-api", 4332),
                          ("konstallation-xkore-e2e", 4333)):
            self.assertEqual(rows[id_]["port"], port)
            self.assertIn("NOT_ALLOCATED", rows[id_]["status"])
            self.assertNotIn(port, allocated)
            self.assertEqual(rows[id_]["evidence"], "OBSERVED_SNAPSHOT")
            self.assertFalse(data["pool"]["start"] <= port <= data["pool"]["end"])
        self.assertEqual(data["decision_status"], "proposed")


if __name__ == "__main__":
    unittest.main()
