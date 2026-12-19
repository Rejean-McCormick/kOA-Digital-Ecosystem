"""Identity and path checks for the aligned Klinik workspace, not qualification."""
import json
import unittest
from pathlib import Path, PureWindowsPath

INV = Path(__file__).resolve().parents[1] / 'docs/inventory'
OWNER = 'Rejean-McCormick/'

def load(name):
    return json.loads((INV / name).read_text(encoding='utf-8'))

class KlinikRepositoryReconciliation(unittest.TestCase):
    def test_current_identity_paths_and_boundaries(self):
        canonical = load('repositories.json')
        additional = load('additional-repositories.v1.json')
        scope = load('klinik-local-scope.v1.json')
        ledger = load('klinik-repository-reconciliation-2026-12-19.v1.json')
        self.assertEqual(len(canonical), 55)
        by = {r['github_repo']: r for r in canonical + additional['repositories']}
        observed = {r['identity']: r for r in ledger['observations']}
        base = PureWindowsPath(r'C:\mycode\Klinik')
        for name in ('Klinik', 'Pathos', 'Klinik-Pathos-Diag'):
            identity = OWNER + name
            row, obs = by[identity], observed[identity]
            self.assertEqual(row['local_root'], str(base / name))
            self.assertEqual(row['local_root'], obs['declared_source_root'])
            self.assertEqual(row['clone_url'], 'https://github.com/' + identity + '.git')
            self.assertEqual(row['github_repository_id'], obs['github_repository_id'])
            self.assertEqual(row['scope'], 'PUBLIC')
            self.assertFalse(obs['local_git_origin_independently_verified'])
            self.assertFalse(obs['remote_content_match_verified'])
            self.assertFalse(obs['publication_authority'])
            self.assertIn(identity, scope['group']['repositories'])
            if name != 'Klinik-Pathos-Diag':
                wiki = row['wiki']
                self.assertEqual(wiki['local_root'], str(base / (name + '.wiki')))
                self.assertEqual(wiki['clone_url'], 'https://github.com/' + identity + '.wiki.git')
        old = {r['historical_id'] for r in ledger['retired_local_capture_identities']}
        self.assertEqual(len(old), 4)
        self.assertFalse(old.intersection(r['id'] for r in additional['local_snapshot_repositories']))
        self.assertFalse(old.intersection(scope['group']['repositories']))
        rules = {r['catalog_identity']: r for r in load('documentary-sources.v1.json')['observations']}
        for prev in old:
            self.assertEqual(rules[prev]['status'], 'functional_view_consolidated')
            self.assertIsNone(rules[prev]['local_root'])
            self.assertFalse(rules[prev]['code_capture_authority'])
        for r in scope['data_inventory']:
            self.assertEqual(r['local_root'], str(base / 'Data' / r['id']))
            self.assertFalse(r['code_capture_authority'])
        self.assertEqual(scope['runtime']['local_root'], str(base / 'Runtime'))
        self.assertFalse(scope['runtime']['code_capture_authority'])
        self.assertEqual(ledger['current_scope']['declared_code_roots'], 97)
        self.assertFalse(ledger['qualification_authority'])

if __name__ == '__main__':
    unittest.main()
