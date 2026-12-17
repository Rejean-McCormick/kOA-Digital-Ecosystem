import json
from pathlib import Path
import unittest

INV = Path(__file__).resolve().parents[1] / 'docs/inventory'

class DocumentaryRootTests(unittest.TestCase):
    def test_snapshot_observations_do_not_authorize_code(self):
        doc = json.loads((INV/'documentary-sources.v1.json').read_text(encoding='utf8'))
        rules = {r['catalog_identity']: r for r in doc['observations']}
        keyflow=rules['LocalSnapshot/KeyFlow(formulaires)']
        self.assertEqual(keyflow['status'],'functional_view_consolidated')
        self.assertIsNone(keyflow['local_root'])
        self.assertEqual(set(keyflow['documentary_targets']),{'Rejean-McCormick/KeyFlow','Rejean-McCormick/KeyFlow-Diag'})
        self.assertFalse(keyflow['qualification_authority'])
        self.assertFalse(keyflow['publication_authority'])
        for row, root in [(keyflow['historical_parent_observation'],r'C:\mycode\KeyFlow'),
                          (rules['LocalSnapshot/LevelUpDiag_EncyK'],r'C:\mycode\EncyKlopedia\LevelUpDiag-EncyK')]:
            self.assertEqual(row['local_root'],root)
            self.assertEqual(row['status'],'active')
            self.assertEqual(row['evidence_status'],'OBSERVED_SNAPSHOT')
            self.assertIsNone(row['github_identity'])
            self.assertFalse(row['git_origin_verified'])
            self.assertFalse(row['qualification_authority'])
            self.assertRegex(row['source_evidence']['sha256'],r'^[a-f0-9]{64}$')

if __name__ == '__main__':
    unittest.main()
