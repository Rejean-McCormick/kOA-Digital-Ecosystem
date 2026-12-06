import json
from pathlib import Path
import sys
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / 'scripts'))
from render_repository_inventory import render

class UIDesignDefinitionInventoryTests(unittest.TestCase):
    def test_additional_identity_and_reported_roots(self):
        inv = ROOT / 'docs/inventory'
        canonical = json.loads((inv / 'repositories.json').read_text(encoding='utf-8'))
        additional = json.loads((inv / 'additional-repositories.v1.json').read_text(encoding='utf-8'))['repositories']
        identity = 'Rejean-McCormick/kOA-UI_Design-Definition'
        rows = [row for row in additional if row['github_repo'] == identity]
        self.assertEqual(len(rows), 1)
        row = rows[0]
        self.assertEqual(len(canonical), 55)
        self.assertNotIn(identity, [r['github_repo'] for r in canonical])
        self.assertEqual(row['local_root'], r'C:\mycode\kOA_Digital_Ecosystem\kOA-UI_Design-Definition')
        self.assertEqual(row['wiki']['local_root'], row['local_root'] + '.wiki')
        self.assertEqual(row['wiki']['github_url'], row['github_url'] + '/wiki')
        self.assertEqual(row['status'], 'github_verified_local_origin_unverified')
        self.assertEqual(row['wiki']['status'], 'user_reported_path_remote_unverified')
        self.assertNotIn('local_git_marker', row)
        self.assertNotIn('local_home', row['wiki'])
        self.assertEqual(render(ROOT), (inv / 'repositories.md').read_text(encoding='utf-8'))
        self.assertIn('`' + row['wiki']['local_root'] + '`', render(ROOT))

if __name__ == '__main__':
    unittest.main()
