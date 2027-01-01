"""A dated GitHub observation must reconcile to existing C0 inventory, never authorize work."""
import json
from pathlib import Path
import unittest

ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / 'docs/inventory'

def load(name):
    return json.loads((INV / name).read_text(encoding='utf-8'))

class OwnerReconciliationTests(unittest.TestCase):
    def setUp(self):
        self.additional = load('additional-repositories.v1.json')
        self.ledger = load('github-owner-reconciliation-2026-12-21.v1.json')
        self.sections = {
            'canonical': load('repositories.json'),
            'additional': self.additional['repositories'],
            'companion': load('companion-tools.v1.json')['repositories'],
            'supplemental_git_checkouts': self.additional['supplemental_git_checkouts'],
            'remote_identity_observations': self.additional['remote_identity_observations'],
        }
    def test_all_observed_owner_identities_have_one_registration(self):
        identities = {}
        for section, rows in self.sections.items():
            for row in rows:
                key = row['github_repo'].casefold()
                if not key.startswith('rejean-mccormick/'):
                    continue
                self.assertNotIn(key, identities)
                identities[key] = section
        # Reconcile the observation dated 2026-12-21 against the 2026-12-22
        # rename/split, without changing its historical IDs or counts.
        aliases = {
            'rejean-mccormick/koadiag': 'rejean-mccormick/koa-diag',
            'rejean-mccormick/koa-digital-ecosystem-github-audit': 'rejean-mccormick/koa-audit',
            'rejean-mccormick/koa-digital-ecosystem-github-audit.wiki': 'rejean-mccormick/koa-audit.wiki',
        }
        normalize = lambda identity: aliases.get(identity.casefold(), identity.casefold())
        obs = self.ledger['remote_observations']
        self.assertEqual(len(obs), 115)
        self.assertEqual(len({r['github_repository_id'] for r in obs}), 115)
        self.assertEqual(len({r['github_repo'].casefold() for r in obs}), 115)
        self.assertTrue(all(r['visibility'] == 'public' for r in obs))
        self.assertEqual(sum(r['archived'] for r in obs), 3)
        for r in obs:
            self.assertEqual(identities[normalize(r['github_repo'])], r['inventory_section'])
        self.assertEqual(sum(r['inventory_section'] == 'canonical' for r in obs), 55)
        unconfirmed = self.ledger['unconfirmed_declared_non_wiki']
        wikis = self.ledger['declared_wiki_checkouts_excluded']
        expected = set(identities) - {normalize(r['github_repo']) for r in obs}
        # The 23 December Konductor wiki and 29 December XKore candidate
        # postdate this ledger. The latter is not a verified GitHub observation.
        later_wiki = {'rejean-mccormick/konductor.wiki'}
        later_candidate = {'rejean-mccormick/konstallation-xkore'}
        self.assertEqual(expected, {normalize(r['github_repo']) for r in unconfirmed} | {normalize(r) for r in wikis} | {'rejean-mccormick/koa-graph'} | later_wiki | later_candidate)
        candidate = next(r for r in self.sections['additional'] if r['github_repo'].casefold() in later_candidate)
        self.assertEqual(candidate['github_identity_status'], 'INFERRED_CANDIDATE_UNVERIFIED')
        self.assertFalse(candidate['selectable'])
        self.assertFalse(candidate['github_identity_verified'])
        row = next(r for r in self.sections['supplemental_git_checkouts'] if r['github_repo'].casefold() in later_wiki)
        self.assertEqual(row['evidence_date'], '2026-12-23')
        self.assertEqual(row['status'], 'wiki_checkout_snapshot_observed_remote_unverified')
        self.assertFalse(row['publication_authority'])
        self.assertFalse(row['code_capture_authority'])
        self.assertEqual(len(unconfirmed), 8)
        self.assertTrue(all(r['http_status'] == 404 and r['local_observation_retained'] for r in unconfirmed))
        self.assertEqual(len(wikis), 35)
        self.assertTrue(all(r.casefold().endswith('.wiki') for r in wikis))
    def test_remote_identity_observations_do_not_expand_code_or_git_scope(self):
        remote = self.sections['remote_identity_observations']
        self.assertEqual(len(remote), 11)
        self.assertEqual(sum(len(self.sections[k]) for k in ('canonical','additional','companion')) +
                         len(self.additional['local_snapshot_repositories']), 101)
        by = {r['github_repo']: r for r in self.ledger['remote_observations']}
        for r in remote:
            matched = by[r['github_repo']]
            self.assertEqual(r['github_repository_id'],matched['github_repository_id'])
            self.assertEqual(r['github_archived'],matched['archived'])
            self.assertNotIn('local_root',r)
            for k in ('code_capture_authority','git_operation_authority','qualification_authority','publication_authority','local_origin_verified','local_head_verified','wiki_local_root_verified'):
                self.assertIs(r[k],False)
        supplemental = {r['github_repo'] for r in self.sections['supplemental_git_checkouts']}
        self.assertTrue({'Rejean-McCormick/Guild','Rejean-McCormick/Construire-Efficacite-Quebec'} <= supplemental)
    def test_documented_lifecycle_separate_from_archive_status(self):
        remote = {r['github_repo'].split('/')[1]:r for r in self.sections['remote_identity_observations']}
        self.assertTrue(remote['Konnaxion-LevelUpDiag']['github_archived'])
        self.assertTrue(remote['Konnaxion-SecurityDiag']['github_archived'])
        self.assertTrue(remote['Kristal-Reference']['github_archived'])
        self.assertFalse(remote['LevelUpDiag-Kristal']['github_archived'])
        self.assertEqual(remote['LevelUpDiag-Kristal']['functional_successor'],'Rejean-McCormick/KristalDiag')
        self.assertEqual(remote['Konductor-Diag']['github_readme_version_label'],'0.2.0')
        self.assertEqual(remote['Daat_Diag']['github_readme_version_label'],'1.4.0')
        self.assertEqual(remote['Kristal-Kollection']['role_evidence']['status'],'EMPTY_REPOSITORY')
    def test_rendered_views_include_remote_observation_without_path_leak(self):
        rendered = (INV/'repositories.md').read_text(encoding='utf-8')
        guide = (ROOT/'docs/guide/portfolio.md').read_text(encoding='utf-8')
        for row in self.sections['remote_identity_observations']:
            self.assertIn(row['github_url'],rendered)
            self.assertIn(row['github_url'],guide)
            if row['reported_local_root']:
                self.assertIn(row['reported_local_root'],rendered)
                self.assertNotIn(row['reported_local_root'],guide)
        self.assertIn('101 declared historical/current roots; 98 selectable roots',guide)
        self.assertIn('115 public owner repositories',guide)
        self.assertNotIn('C:\\mycode',guide)

if __name__ == '__main__':
    unittest.main()
