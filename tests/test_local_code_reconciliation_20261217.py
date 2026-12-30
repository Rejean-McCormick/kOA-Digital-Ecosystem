"""Current local capture perimeter; operator observations are not qualification."""
import json
import unittest
from pathlib import Path, PureWindowsPath

ROOT=Path(__file__).resolve().parents[1]
INV=ROOT/'docs/inventory'
def load(name):return json.loads((INV/name).read_text(encoding='utf8'))

class LocalCodeReconciliation(unittest.TestCase):
    def test_scope_and_roots_distinct(self):
        canonical=load('repositories.json')
        additional=load('additional-repositories.v1.json')
        companions=load('companion-tools.v1.json')['repositories']
        local=additional['local_snapshot_repositories']
        self.assertEqual((len(canonical),len(additional['repositories']),len(companions),len(local)),(55,31,4,11))
        rows=canonical+additional['repositories']+companions+local
        self.assertEqual(len({(r.get('github_repo') or r['id']).casefold() for r in rows}),101)
        self.assertEqual(len({PureWindowsPath(r['local_root']) for r in rows}),101)
        # Registration of the application candidate does not enroll a code root.
        excluded=[r for r in rows if r.get('selectable') is False and r.get('code_capture_authority') is False]
        self.assertEqual([r['github_repo'] for r in excluded], ['Rejean-McCormick/Konstallation-XKore'])
        self.assertEqual(len(rows)-len(excluded),100)
        for r in local:
            self.assertTrue(r['id'].startswith('LocalSnapshot/'))
            self.assertIsNone(r['github_repo'])
            self.assertIsNone(r['github_url'])
            self.assertEqual(r['scope'],'UNKNOWN')
            self.assertIs(r['code_capture_authority'],True)
            self.assertFalse(r['publication_authority'])
            self.assertFalse(r['qualification_authority'])
        by={r['github_repo']:r for r in additional['repositories']}
        self.assertEqual(by['Rejean-McCormick/Grammatical-Framework-audit']['local_root'],
                         r'C:\mycode\Grammatical-Framework\Grammatical-Framework-audit')
        self.assertEqual(by['Rejean-McCormick/MediKristal']['local_root'],
                         r'C:\mycode\Kristal\-MediKristal\MediKristal')
        self.assertEqual(by['Rejean-McCormick/MediKristal']['wiki']['local_root'],
                         r'C:\mycode\Kristal\-MediKristal\MediKristal.wiki')
        rules={r['catalog_identity']:r for r in load('documentary-sources.v1.json')['observations']}
        self.assertEqual(rules['LocalSnapshot/gf-audit-reports']['local_root'],r'C:\mycode\Grammatical-Framework\gf-audit')
        self.assertTrue(rules['LocalSnapshot/gf-audit-reports']['catalog_visible'])
        self.assertEqual(rules['LocalSnapshot/KinCityV36']['documentary_targets'],['Rejean-McCormick/Kin-City'])
        observed=load('docserver-local-scope-reconciliation-2026-12-17.v1.json')
        self.assertEqual(observed['expected_scope']['code_roots_expected'],92)
        self.assertEqual(observed['expected_scope']['outside_code_expected'],3)
        self.assertEqual(set(observed['local_documentary_only']),
                         {'LocalSnapshot/gf-audit-reports','LocalSnapshot/mediatheque-references','LocalSnapshot/Univers-Cite-Catho'})
        self.assertFalse(observed['publication_authority'])
