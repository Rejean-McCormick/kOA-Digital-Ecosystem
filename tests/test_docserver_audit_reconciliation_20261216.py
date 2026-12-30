"""Assertions for current declared and selected local roots, not qualification."""
import json
import re
import unittest
from pathlib import Path, PureWindowsPath
INV=Path(__file__).resolve().parents[1]/'docs/inventory'
def read(n): return json.loads((INV/n).read_text(encoding='utf8'))
class CatalogueAuditTest(unittest.TestCase):
    def test_three_registers_and_verified_redirect(self):
        canonical=read('repositories.json')
        additional=read('additional-repositories.v1.json')['repositories']
        companion=read('companion-tools.v1.json')['repositories']
        rows=canonical+additional+companion
        # The 29 December XKore candidate joins the declared register, not the earlier
        # selected capture scope or the canonical architecture baseline.
        self.assertEqual((len(canonical),len(additional),len(companion)),(55,31,4))
        self.assertEqual(len({r['github_repo'].casefold() for r in rows}),90)
        self.assertEqual(len({PureWindowsPath(r['local_root']) for r in rows}),90)
        self.assertEqual({r['github_repo'] for r in rows if r.get('selectable') is False and r.get('code_capture_authority') is False},
                         {'Rejean-McCormick/Konstallation-XKore'})
        by={r['github_repo']:r for r in additional}
        uckk=by['Rejean-McCormick/UCKK']
        self.assertEqual(uckk['verified_remote_aliases'],['Rejean-McCormick/UCKK-Moodle'])
        self.assertEqual(uckk['local_root'],r'C:\mycode\UCKK\uckk-moodle')
        self.assertNotIn('Rejean-McCormick/UCKK-Moodle',by)
        for n in ('BoKristal','LevelUpDiag'):
            row=by['Rejean-McCormick/'+n]
            self.assertEqual(row['github_url'],'https://github.com/Rejean-McCormick/'+n)
            self.assertEqual(row['scope'],'PUBLIC')
            self.assertEqual(row['remote_lookup_status'],'VERIFIED_PUBLIC')
            self.assertFalse(row['publication_authority'])
        self.assertNotIn('Rejean-McCormick/Ekole-Atelier-Images',by)
        self.assertEqual(sum(r['github_repo']=='Rejean-McCormick/Iconik' for r in rows),1)
        current=read('docserver-remote-reconciliation-2026-12-16.v1.json')
        self.assertEqual(current['new_scope']['code_roots_expected'],75)
        self.assertEqual(current['new_scope']['catalogue_projects_expected'],93)
        self.assertFalse(current['publication_authority'])
        observations=read('documentary-sources.v1.json')['observations']
        old=next(r for r in observations if r['catalog_identity']=='Rejean-McCormick/Ekole-Atelier-Images')
        self.assertEqual(old['status'],'functional_view_consolidated')
        self.assertEqual(old['documentary_targets'],['Rejean-McCormick/Iconik'])
        self.assertFalse(old['code_authority'])
        ext=[r for r in rows if r['github_repo'].startswith('MA-Gustave/')]
        self.assertEqual(len(ext),4)
        for row in ext:
            self.assertEqual(row['repository_relationship'],'external_reference_read_only')
            self.assertFalse(row['publication_authority'])
            self.assertFalse(row['qualification_authority'])
    def test_profile_atlas_registered_once(self):
        ident='Rejean-McCormick/Rejean-McCormick'
        additional=read('additional-repositories.v1.json')['repositories']
        row=next(r for r in additional if r['github_repo']==ident)
        self.assertEqual(row['local_root'],r'C:\mycode\Rejean-McCormick')
        self.assertEqual(row['local_git_marker'],row['local_root']+r'\.git')
        self.assertEqual(row['github_url'],'https://github.com/'+ident)
        self.assertEqual(row['scope'],'PUBLIC')
        self.assertEqual(row['status'],'github_verified_local_origin_unverified')
        self.assertNotIn('wiki',row)
        for field in ('publication_authority','qualification_authority'):
            self.assertFalse(row[field])
        self.assertNotIn(ident,{r['catalog_identity'] for r in read('documentary-sources.v1.json')['observations']})
        self.assertIn(row['github_url'],(INV/'repositories.md').read_text(encoding='utf8'))
        obs=read('profile-source-observation-2026-12-17.v1.json')
        self.assertEqual(obs['observation']['github_repository_id'],row['github_repository_id'])
        self.assertFalse(obs['observation']['local_git_origin_independently_verified'])
        self.assertFalse(obs['observation']['exact_revision_verified'])
        self.assertFalse(obs['observation']['remote_readme_publication_verified'])
        self.assertEqual(obs['new_scope'],{'canonical':55,'additional':20,'companions':3,'code_roots_expected':78,'catalogue_projects_expected':95,'outside_code_expected':17})
        self.assertFalse(obs['publication_authority'])
        self.assertFalse(obs['qualification_authority'])
    def test_keyflow_separate_checkout_and_wiki(self):
        additional=read('additional-repositories.v1.json')['repositories']
        by={r['github_repo']:r for r in additional}
        product=by['Rejean-McCormick/KeyFlow']; diag=by['Rejean-McCormick/KeyFlow-Diag']
        self.assertEqual(product['local_root'],r'C:\mycode\KeyFlow\KeyFlow')
        self.assertEqual(diag['local_root'],r'C:\mycode\KeyFlow\KeyFlow-Diag')
        self.assertEqual(product['wiki']['local_root'],r'C:\mycode\KeyFlow\KeyFlow.wiki')
        self.assertEqual(product['scope'],diag['scope'])
        self.assertEqual(product['scope'],'PUBLIC')
        for row in (product,diag):
            self.assertEqual(row['status'],'github_verified_local_origin_unverified')
            self.assertFalse(row['publication_authority'])
        self.assertNotIn('Rejean-McCormick/KeyFlow.wiki',by)
        rule=next(r for r in read('documentary-sources.v1.json')['observations']
                  if r['catalog_identity']=='LocalSnapshot/KeyFlow(formulaires)')
        self.assertEqual(rule['status'],'functional_view_consolidated')
        self.assertIsNone(rule['local_root'])
        self.assertEqual(set(rule['documentary_targets']),{'Rejean-McCormick/KeyFlow','Rejean-McCormick/KeyFlow-Diag'})
        obs=read('keyflow-source-observations-2026-12-16.v1.json')
        self.assertEqual(obs['new_scope']['code_roots_expected'],77)
        self.assertEqual(obs['new_scope']['catalogue_projects_expected'],94)
        self.assertEqual([r['file_count'] for r in obs['observations']],[32,38,21])
        for row in obs['observations']:
            self.assertRegex(row['archive_sha256'],r'^[0-9a-f]{64}$')
            self.assertFalse(row['git_origin_verified'])
    def test_secondary_checkout_distinct_and_audit_evidence(self):
        observations=read('documentary-sources.v1.json')['observations']
        secondary=next(r for r in observations if r['catalog_identity']=='LocalSnapshot/mediatheque-references')
        self.assertEqual(secondary['local_root'],r'C:\mycode\EncyKlopedia\mediatheque-references')
        self.assertEqual(secondary['github_identity'],'Rejean-McCormick/Mediatheque-blank')
        self.assertFalse(secondary['code_authority'])
        report=read('docserver-catalog-audit-2026-12-16.v1.json')
        self.assertRegex(report['source_sha256'],r'^[a-f0-9]{64}$')
        self.assertEqual(report['observed']['documentary_roots_present'],94)
        self.assertEqual(report['decisions']['expected_registered_code_roots'],76)
        self.assertEqual(report['decisions']['expected_outside_code_scope'],18)
        self.assertFalse(report['publication_authority'])
if __name__=='__main__': unittest.main()
