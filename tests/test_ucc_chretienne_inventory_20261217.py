"""Verify UCC encyclopaedia identity and separate Catholic project inventory."""
import json
import unittest
from pathlib import Path

INV=Path(__file__).resolve().parents[1]/'docs/inventory'
def load(filename):return json.loads((INV/filename).read_text(encoding='utf8'))

class UccInventoryReconciliation(unittest.TestCase):
    def test_current_scope_and_names(self):
        additional=load('additional-repositories.v1.json')
        git={r['github_repo']:r for r in additional['repositories']}
        local={r['id']:r for r in additional['local_snapshot_repositories']}
        # The 29 December XKore declaration is a later unselected identity; it
        # does not alter the historical UCC declaration or its observed totals.
        self.assertEqual((len(git),len(local)),(31,11))
        self.assertIs(git['Rejean-McCormick/Konstallation-XKore']['selectable'],False)
        r=git['Rejean-McCormick/Univers-Cite-Chretienne']
        self.assertNotIn('LocalSnapshot/Univers-Cite-Chretienne',local)
        self.assertEqual(r['name'],'Univers-Cité Chrétienne')
        self.assertEqual(r['operator_reported_site'],'https://ucc.uckk.org')
        self.assertEqual(r['github_repo'],'Rejean-McCormick/Univers-Cite-Chretienne')
        self.assertEqual(r['github_url'],'https://github.com/Rejean-McCormick/Univers-Cite-Chretienne')
        self.assertEqual(r['scope'],'PUBLIC')
        self.assertFalse(r['publication_authority'])
        self.assertFalse(r['qualification_authority'])
        self.assertEqual(r['local_root'],r'C:\mycode\KatholiK\Univers-Cite-Chretienne')
        self.assertEqual(r['historical_local_root'],r'C:\mycode\UCKK\Univers-Cite-Catho')
        self.assertNotIn('LocalSnapshot/Univers-Cite-Catho',local)
        self.assertEqual(git['Rejean-McCormick/calendrier-catholique']['observed_remote_size_kib'],0)
        self.assertEqual(git['Rejean-McCormick/Mediatheque-Catho']['wiki']['local_root'],
                         r'C:\mycode\KatholiK\Mediatheque-Catho.wiki')
        rules={r['catalog_identity']:r for r in load('documentary-sources.v1.json')['observations']}
        self.assertEqual(rules['LocalSnapshot/Univers-Cite-Catho']['documentary_targets'],['Rejean-McCormick/Univers-Cite-Chretienne'])
        self.assertEqual(rules['Rejean-McCormick/Univers-Cite-Chretienne']['display_name'],'Univers-Cité Chrétienne')
        obs=load('docserver-ucc-chretienne-inventory-2026-12-17.v1.json')
        self.assertEqual(obs['expected_scope']['code_roots_expected'],95)
        self.assertEqual(obs['expected_scope']['catalogue_projects_expected'],97)
        self.assertEqual(set(obs['local_documentary_only']),{'LocalSnapshot/gf-audit-reports','LocalSnapshot/mediatheque-references'})
        self.assertEqual(obs['current_source_root'],r['local_root'])
        self.assertEqual(rules['Rejean-McCormick/Univers-Cite-Chretienne']['local_root'],r['local_root'])
        self.assertEqual(rules['LocalSnapshot/Univers-Cite-Catho']['owner_root'],r['local_root'])
        self.assertIsNone(rules['LocalSnapshot/Univers-Cite-Chretienne']['local_root'])
        self.assertEqual(rules['LocalSnapshot/Univers-Cite-Chretienne']['documentary_targets'],[r['github_repo']])
        relocation=obs['observations'][-1]
        self.assertEqual(relocation['kind'],'operator_reported_relocation')
        self.assertEqual(relocation['byte_identical_project_files'],291)
        self.assertEqual(relocation['declared_source_root'],r['local_root'])
        self.assertEqual(relocation['changed_snapshot_metadata'],['SNAPSHOT_INDEX.txt'])
        page=obs['public_site_observations'][0]
        self.assertEqual(page['observed_public_title'],'Univers-Cité chrétienne')
        self.assertEqual(page['url'],'https://ucc.uckk.org')
        self.assertEqual(page['classification'],'OBSERVED_PUBLIC_PAGE')
        self.assertEqual((page['reported_learning_paths'],page['reported_seminar_plans']),(11,110))
        self.assertIn('relational encyclopaedia',r['role'])
        self.assertIn('not a doctrinal or intellectual boundary',r['role'])
        self.assertEqual(r['public_site_observation']['ledger'],'docs/inventory/docserver-ucc-chretienne-inventory-2026-12-17.v1.json')
        for x in obs['observations']:
            self.assertRegex(x['sha256'],r'^[a-f0-9]{64}$')
            self.assertFalse(x['publication_authority'])
