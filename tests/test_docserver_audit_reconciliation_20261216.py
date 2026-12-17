"""Assertions for the selected local-capture scope, not qualification."""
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
        self.assertEqual((len(canonical),len(additional),len(companion)),(55,17,3))
        self.assertEqual(len({r['github_repo'].casefold() for r in rows}),75)
        self.assertEqual(len({PureWindowsPath(r['local_root']) for r in rows}),75)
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
