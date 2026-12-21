"""Repository discovery evidence; not owner code or deployment qualification."""
import json
import unittest
from pathlib import Path, PureWindowsPath

INV = Path(__file__).resolve().parents[1] / 'docs/inventory'
OWNER = 'Rejean-McCormick/'
BASE = PureWindowsPath(r'C:\mycode\kOA_Digital_Ecosystem')
LEDGER = 'workflow-wormhole-repository-observations-2026-12-21.v1.json'


def read(name):
    return json.loads((INV / name).read_text(encoding='utf-8'))


class WorkflowWormholeInventory(unittest.TestCase):
    def test_exact_identity_and_associated_wiki_not_canonical(self):
        canonical = read('repositories.json')
        additional = read('additional-repositories.v1.json')
        companions = read('companion-tools.v1.json')['repositories']
        ledger = read(LEDGER)
        ids = [r['github_repo'].casefold() for r in canonical + additional['repositories'] + companions]
        self.assertEqual(len(ids), len(set(ids)))
        self.assertEqual(len(canonical), 55)
        by = {r['github_repo']: r for r in additional['repositories']}
        observations = {o['identity']: o for o in ledger['observations']}
        for name in ('kOA-Workflow', 'kOA-Wormhole'):
            ident = OWNER + name
            r, o = by[ident], observations[ident]
            url = 'https://github.com/' + ident
            self.assertEqual(r['local_root'], str(BASE / name))
            self.assertEqual(r['wiki']['local_root'], str(BASE / (name + '.wiki')))
            self.assertEqual(r['wiki']['local_home'], str(BASE / (name + '.wiki') / 'Home.md'))
            self.assertEqual(r['github_url'], url)
            self.assertEqual(r['clone_url'], url + '.git')
            self.assertEqual(r['wiki']['github_url'], url + '/wiki')
            self.assertEqual(r['wiki']['clone_url'], url + '.wiki.git')
            self.assertEqual(r['github_repository_id'], o['github_metadata_observation']['repository_id'])
            self.assertEqual(r['github_default_branch'], 'main')
            self.assertEqual(r['status'], 'github_verified_local_origin_unverified')
            self.assertEqual(r['wiki']['wiki_web_page_observation'], 'VERIFIED_PUBLIC')
            self.assertTrue(o['github_wiki_observation']['clone_url_displayed_by_github'])
            self.assertFalse(o['github_wiki_observation']['git_remote_revision_verified'])
            self.assertEqual(r['latest_snapshot_observation']['ledger'], 'docs/inventory/' + LEDGER)
            for snapshot in (o['repository_snapshot'], o['wiki_snapshot']):
                self.assertRegex(snapshot['archive_sha256'], r'^[0-9a-f]{64}$')
                self.assertEqual(snapshot['local_git_origin'], 'UNKNOWN')
                self.assertEqual(snapshot['local_git_head'], 'UNKNOWN')
            self.assertEqual(r['local_root'], o['repository_snapshot']['declared_source_root'])
            self.assertEqual(r['wiki']['local_root'], o['wiki_snapshot']['declared_source_root'])
            self.assertNotIn(ident.casefold(), {row['github_repo'].casefold() for row in canonical})
            self.assertNotIn((ident + '.wiki').casefold(), ids)
            self.assertNotIn(ident, {row['github_repo'] for row in additional['supplemental_git_checkouts']})
            for field in ('publication_authority', 'qualification_authority'):
                self.assertFalse(r[field])
                self.assertFalse(o[field])
            self.assertFalse(o['remote_content_match_verified'])
            self.assertEqual(o['tests_executed'], 'NOT_RUN')
            self.assertIn(url, (INV / 'repositories.md').read_text(encoding='utf-8'))
        self.assertEqual(ledger['current_scope']['declared_code_roots'], 99)

    def test_workflow_snapshot_version_differs_from_observed_remote(self):
        by = {o['identity']: o for o in read(LEDGER)['observations']}
        workflow = by[OWNER + 'kOA-Workflow']
        self.assertEqual(workflow['observed_version'], '1.2.1')
        self.assertEqual(workflow['github_metadata_observation']['observed_version'], '1.1.0')
        compare = {f['path']: f for f in workflow['github_metadata_observation']['file_comparisons']}
        self.assertFalse(compare['package.json']['byte_match'])
        self.assertFalse(workflow['local_git_origin_independently_verified'])


if __name__ == '__main__':
    unittest.main()
