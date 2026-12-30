"""Current C0 Git roots and retained local-observation provenance."""
import json
import unittest
from pathlib import Path, PureWindowsPath

INV=Path(__file__).resolve().parents[1]/'docs/inventory'
def load(name): return json.loads((INV/name).read_bytes())

class GitRootReconciliationTests(unittest.TestCase):
    def test_current_roots_and_prior_identity_perimeter(self):
        canon=load('repositories.json')
        add=load('additional-repositories.v1.json')
        companions=load('companion-tools.v1.json')['repositories']
        local=add['local_snapshot_repositories']
        rows=canon+add['repositories']+companions+local
        self.assertEqual((len(canon),len(add['repositories']),len(companions),len(local)),(55,31,4,11))
        self.assertEqual(len({(r.get('github_repo') or r['id']).casefold() for r in rows}),101)
        self.assertEqual(len({PureWindowsPath(r['local_root']) for r in rows}),101)
        # This later user-declared path is not an enrolled Git or code root.
        excluded=[r for r in rows if r.get('selectable') is False and r.get('code_capture_authority') is False]
        self.assertEqual([r['github_repo'] for r in excluded], ['Rejean-McCormick/Konstallation-XKore'])
        self.assertEqual(len(rows)-len(excluded),100)
        by={r.get('github_repo') or r['id']:r for r in rows}
        rules={r['catalog_identity']:r for r in load('documentary-sources.v1.json')['observations']}
        rec=load('docserver-git-root-reconciliation-2026-12-18.v1.json')
        self.assertEqual(rec['expected_scope']['declared_code_roots'],95)
        paths={
            'Rejean-McCormick/Ekole-Kalendar':r'C:\mycode\Ekole\ekole-calendrier\Kalendar',
            'Rejean-McCormick/Univers-Cite-Chretienne':r'C:\mycode\KatholiK\Univers-Cite-Chretienne',
            'Rejean-McCormick/MediKristal':r'C:\mycode\Kristal\-MediKristal\MediKristal',
            'Rejean-McCormick/MediKristal-LevelUpDiag-':r'C:\mycode\Kristal\-MediKristal\LevelUpDiag-MediKristal',
        }
        self.assertEqual({r['github_repo'] for r in rec['observations']},set(paths))
        for obs in rec['observations']:
            ident=obs['github_repo']
            r=by[ident]
            self.assertEqual(r['local_root'],paths[ident])
            self.assertEqual(r['local_root'],obs['local_git_top_level'])
            self.assertEqual(r['github_repository_id'],obs['github_repository_id'])
            self.assertEqual(obs['operator_reported_origin'],ident)
            self.assertEqual(obs['git_head'],'UNKNOWN')
            self.assertFalse(obs['local_git_origin_independently_verified'])
            self.assertFalse(obs['exact_revision_verified'])
            self.assertFalse(r['publication_authority'])
            self.assertFalse(r['qualification_authority'])
            if 'wiki' in obs:
                self.assertEqual(r['wiki']['local_root'],obs['wiki']['local_root'])
                self.assertNotIn(ident+'.wiki',by)
        for old,new in [('LocalSnapshot/ekole-calendrier','Rejean-McCormick/Ekole-Kalendar'),
                        ('LocalSnapshot/Univers-Cite-Chretienne','Rejean-McCormick/Univers-Cite-Chretienne')]:
            self.assertNotIn(old,by)
            self.assertEqual(rules[old]['status'],'functional_view_consolidated')
            self.assertIsNone(rules[old]['local_root'])
            self.assertEqual(rules[old]['documentary_targets'],[new])
            self.assertEqual(rules[new]['local_root'],paths[new])
        self.assertNotIn('Rejean-McCormick/Ekole-Kalendar',
                         {r['github_repo'] for r in add['supplemental_git_checkouts']})
        self.assertEqual(rec['historical_supplemental_checkout']['github_repo'],
                         'Rejean-McCormick/Ekole-Kalendar')
        self.assertFalse(rec['historical_supplemental_checkout']['code_capture_authority'])

    def test_dated_snapshot_root_remains_historical(self):
        ledger=load('code-snapshots-55-2026-11-23.v1.json')
        d=next(r for r in ledger['repositories'] if r['repository']=='Rejean-McCormick/MediKristal-LevelUpDiag-')
        self.assertEqual(d['declared_source_root'],r'C:\mycode\Kristal\MediKristal\LevelUpDiag-MediKristal')
        self.assertIsNone(d['git_revision'])
        self.assertEqual(d['tests_executed'],'NOT_RUN')
