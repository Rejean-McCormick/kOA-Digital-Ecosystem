"""Check the C0 migration and sighted archive evidence, not owner runtime qualification."""
import json
import re
import unittest
from pathlib import Path, PureWindowsPath
from scripts.render_ecosystem_guide import render_local_capture
from scripts.render_repository_inventory import render

ROOT=Path(__file__).resolve().parents[1]
INV=ROOT/'docs/inventory'
OLD='LocalSnapshot/Konnaxion-Universe-Worlds-Manager'
NEW='LocalSnapshot/Kosmark'
OLD_ROOT=r'C:\mycode\Konnaxion\Konnaxion-Universe-Worlds-Manager'
NEW_ROOT=r'C:\mycode\Konnaxion\Kosmark'
LEDGER='docs/inventory/kosmark-observation-2026-12-25.v1.json'

def load(name):
    return json.loads((INV/name).read_text(encoding='utf8'))

class KosmarkCoordination(unittest.TestCase):
    def setUp(self):
        self.extra=load('additional-repositories.v1.json')
        self.local=self.extra['local_snapshot_repositories']
        self.row=next(r for r in self.local if r['id']==NEW)
        self.evidence=load('kosmark-observation-2026-12-25.v1.json')
        self.rules={r['catalog_identity']:r for r in load('documentary-sources.v1.json')['observations']}

    def test_single_renamed_selected_root(self):
        canonical=load('repositories.json')
        companions=load('companion-tools.v1.json')['repositories']
        rows=canonical+self.extra['repositories']+companions+self.local
        self.assertEqual((len(canonical),len(self.local),len(rows)),(55,11,101))
        self.assertEqual(len({PureWindowsPath(r['local_root']) for r in rows}),101)
        archived={k for k,v in self.rules.items() if v['status']=='archived'}
        # C0 still selects 98 roots: two previously retired roots and the new
        # operator-declared, non-enrolled XKore candidate are not selectable.
        self.assertEqual(sum((r.get('github_repo') or r.get('id')) not in archived
                             and r.get('selectable',True) is True for r in rows),98)
        self.assertEqual([r['github_repo'] for r in rows if r.get('selectable') is False],
                         ['Rejean-McCormick/Konstallation-XKore'])
        self.assertEqual(sum(r.get('id')==NEW for r in rows),1)
        self.assertFalse(any(r.get('id')==OLD or r['local_root']==OLD_ROOT for r in rows))
        self.assertEqual(self.row['local_root'],NEW_ROOT)
        self.assertEqual(self.row['observed_version'],'5.0.0')
        self.assertEqual(self.row['historical_identity'],OLD)
        self.assertEqual(self.row['historical_local_root'],OLD_ROOT)
        for r in (self.row,self.evidence):
            self.assertIsNone(r['github_repo'])
            self.assertIsNone(r['github_url'])
            self.assertIs(r['code_capture_authority'],True)
            for key in ('git_operation_authority','publication_authority','qualification_authority'):
                self.assertIs(r[key],False)

    def test_catalogue_redirect_not_second_root(self):
        r=self.rules[OLD]
        self.assertEqual(r['status'],'functional_view_consolidated')
        self.assertIsNone(r['local_root'])
        self.assertFalse(r['code_authority'])
        self.assertEqual(r['documentary_targets'],[NEW])
        self.assertEqual(r['historical_local_root'],OLD_ROOT)
        self.assertEqual(self.rules[NEW]['local_root'],NEW_ROOT)
        self.assertEqual(self.rules[NEW]['status'],'active')
        self.assertEqual(self.rules[NEW]['source_evidence']['ledger'],LEDGER)
        old=load('docserver-local-scope-reconciliation-2026-12-17.v1.json')
        self.assertTrue(any(r['id']==OLD and r['local_root']==OLD_ROOT for r in old['local_code_roots']))

    def test_observation_integrity_and_no_qualification_claim(self):
        d=self.evidence
        self.assertEqual(d['classification'],'OBSERVED_SNAPSHOT')
        self.assertEqual(self.row['latest_snapshot_observation']['ledger'],LEDGER)
        self.assertEqual(d['declared_source_root'],NEW_ROOT)
        self.assertEqual(d['qualification'],'NOT_EVALUATED')
        self.assertEqual(d['owner_tests_executed'],'NOT_RUN')
        self.assertFalse(d['native_effect'])
        a=d['archive']
        self.assertEqual((a['project_file_count'],a['zip_member_count']),(41,42))
        self.assertRegex(a['sha256'],r'^[a-f0-9]{64}$')
        self.assertRegex(a['snapshot_index_sha256'],r'^[a-f0-9]{64}$')
        files=d['source_files']
        self.assertEqual(len(files),len({f['path'] for f in files}))
        self.assertEqual(len(files),41)
        for f in files:
            self.assertRegex(f['sha256'],r'^[a-f0-9]{64}$')
            self.assertGreater(f['bytes'],0)
        self.assertTrue({'kosmark.py','Kosmark.pyw','README_KOSMARK_V5.md'}.issubset({f['path'] for f in files}))
        self.assertFalse(d['documented_native_boundary']['contract_adoption_verified'])

    def test_navigation_projection_and_links(self):
        self.assertEqual((INV/'repositories.md').read_text(encoding='utf8'),render(ROOT))
        guide=(ROOT/'docs/guide/portfolio.md').read_text(encoding='utf8')
        self.assertIn('\n'.join(render_local_capture(self.local)),guide)
        self.assertNotIn('\x60'+OLD+'\x60',guide)
        self.assertNotIn(NEW_ROOT,guide)
        self.assertIn(self.row['description'],(INV/'GITHUB_DESCRIPTIONS.md').read_text(encoding='utf8'))
        self.assertLessEqual(len(self.row['description']),350)
        doc=ROOT/'docs/2-Technical-Reference/40-integration/kosmark/README.md'
        for target in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf8')):
            self.assertTrue((doc.parent/target).is_file(),target)

if __name__=='__main__':
    unittest.main()
