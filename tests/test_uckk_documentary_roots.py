import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]

class UCKKDocumentaryRootsTests(unittest.TestCase):
    def test_local_roots_and_authority(self):
        inventory = ROOT / 'docs/inventory'
        data = json.loads((inventory / 'documentary-sources.v1.json').read_text(encoding='utf-8'))
        row = next(r for r in data['observations'] if r['catalog_identity'] == 'Rejean-McCormick/UCKK')
        self.assertEqual(row['status'], 'active')
        self.assertEqual(row['local_root'], r'C:\mycode\UCKK\uckk-moodle')
        self.assertEqual(row['github_identity'], 'Rejean-McCormick/UCKK')
        self.assertEqual(row['observed_origin'], 'Rejean-McCormick/UCKK-Moodle')
        self.assertFalse(row['exact_revision_verified'])
        self.assertFalse(row['publication_authority'])
        row = row['historical_functional_domain_observation']
        self.assertEqual(row['status'], 'functional_domain_only')
        self.assertIsNone(row['local_root'])
        expected = {
            'LocalSnapshot/uckk-moodle': r'C:\mycode\UCKK\uckk-moodle',
            'Rejean-McCormick/UCKK-Assets': r'C:\mycode\UCKK\UCKK_Assets',
        }
        rows = row['documentary_target_observations']
        self.assertEqual({r['target']: r['local_root'] for r in rows}, expected)
        for r in rows:
            self.assertIn(r['target'], row['documentary_targets'])
            self.assertEqual(r['local_git_marker'], r['local_root'] + '\\.git')
            self.assertEqual(r['status'], 'USER_REPORTED_GIT_MARKER')
            self.assertFalse(r['git_origin_verified'])
            self.assertFalse(r['exact_revision_verified'])
        self.assertIsNone(rows[0]['github_identity'])
        canonical = json.loads((inventory / 'repositories.json').read_text(encoding='utf-8'))
        self.assertEqual(len(canonical), 55)
        assets = next(r for r in canonical if r['github_repo'] == 'Rejean-McCormick/UCKK-Assets')
        self.assertEqual(assets['local_root'], expected[assets['github_repo']])

if __name__ == '__main__':
    unittest.main()
