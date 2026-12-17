import json
from pathlib import Path
import unittest

INV = Path(__file__).resolve().parents[1] / 'docs/inventory'

class DocumentaryRootTests(unittest.TestCase):
    def test_snapshot_observations_do_not_authorize_code(self):
        doc = json.loads((INV/'documentary-sources.v1.json').read_text(encoding='utf8'))
        rules = {r['catalog_identity']: r for r in doc['observations']}
        for name, root in [('LocalSnapshot/KeyFlow(formulaires)',r'C:\mycode\KeyFlow'),
                           ('LocalSnapshot/LevelUpDiag_EncyK',r'C:\mycode\EncyKlopedia\LevelUpDiag-EncyK')]:
            row = rules[name]
            self.assertEqual(row['local_root'],root)
            self.assertEqual(row['status'],'active')
            self.assertEqual(row['evidence_status'],'OBSERVED_SNAPSHOT')
            self.assertIsNone(row['github_identity'])
            self.assertFalse(row['git_origin_verified'])
            self.assertFalse(row['qualification_authority'])
            self.assertRegex(row['source_evidence']['sha256'],r'^[a-f0-9]{64}$')

if __name__ == '__main__':
    unittest.main()
