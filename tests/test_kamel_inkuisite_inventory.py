import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "scripts"))
from render_repository_inventory import render


class KamelInkuisiteInventoryTests(unittest.TestCase):
    def test_registration_and_rendering(self):
        inv = ROOT / "docs/inventory"
        canonical = json.loads((inv / "repositories.json").read_text(encoding="utf-8"))
        additional = json.loads((inv / "additional-repositories.v1.json").read_text(encoding="utf-8"))["repositories"]
        self.assertEqual(len(canonical), 55)
        rows = {row["github_repo"]: row for row in additional}
        self.assertEqual(len(rows), len(additional))
        reported_roots = {
            "Kamel": r"C:\mycode\Kamel\Kamel",
            "Inkuisite": r"C:\mycode\Ekole\Inkuisite",
        }
        for slug, local_root in reported_roots.items():
            identity = "Rejean-McCormick/" + slug
            self.assertNotIn(identity, {r["github_repo"] for r in canonical})
            self.assertIn(identity, rows)
            self.assertEqual(rows[identity]["local_root"], local_root)
            self.assertEqual(rows[identity]["local_git_marker"], local_root + r"\.git")
        self.assertEqual(rows["Rejean-McCormick/Kamel"]["scope"], "UNKNOWN")
        inkui = rows["Rejean-McCormick/Inkuisite"]
        self.assertEqual(inkui["status"], "github_verified_local_origin_unverified")
        self.assertEqual(inkui["wiki"]["github_url"], inkui["github_url"] + "/wiki")
        self.assertEqual(inkui["wiki"]["local_root"], "Unknown")
        self.assertEqual(render(ROOT), (inv / "repositories.md").read_text(encoding="utf-8"))
