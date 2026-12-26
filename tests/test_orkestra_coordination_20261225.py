"""Offline C0 alignment checks; no owner adoption, Git or capture effects."""
from pathlib import Path
import json,re,unittest,copy
from scripts.render_repository_inventory import render
from scripts.render_ecosystem_guide import render_unselected_local
ROOT=Path(__file__).resolve().parents[1]
INV=ROOT/'docs/inventory'
def load(p):return json.loads(p.read_text(encoding='utf-8'))
class OrKestraCoordination(unittest.TestCase):
    def setUp(self):
        self.additional=load(INV/'additional-repositories.v1.json')
        self.ledger=load(INV/'orkestra-observation-2026-12-25.v1.json')
        self.row=next(r for r in self.additional['unselected_local_snapshot_observations'] if r['id']=='LocalSnapshot/OrKestra')
    def test_unselected_identity_not_enrolled(self):
        self.assertEqual(self.row['id'],self.ledger['identity'])
        self.assertEqual(self.row['local_root'],self.ledger['local_root'])
        self.assertEqual(len(load(INV/'repositories.json')),55)
        self.assertEqual(len(self.additional['local_snapshot_repositories']),11)
        self.assertNotIn(self.row['id'],{x['id'] for x in self.additional['local_snapshot_repositories']})
        for d in (self.row,self.ledger):
            self.assertIsNone(d['github_repo'])
            for k in ('code_capture_authority','git_operation_authority','publication_authority','qualification_authority'):self.assertIs(d[k],False)
        self.assertEqual(self.row['latest_snapshot_observation']['ledger'],'docs/inventory/orkestra-observation-2026-12-25.v1.json')
    def test_pinned_contract_versions(self):
        refs=self.ledger['platform_contract_references']
        self.assertEqual({x['assignment'] for x in refs},{f'P{i:03}' for i in range(1,25)})
        self.assertTrue(all(x['version']=='0.1.0' and x['qualification']=='LOCAL_REVIEW_CANDIDATE' for x in refs))
        schemas=self.ledger['local_draft_schema_references'];self.assertEqual(len(schemas),9)
        nexts=self.ledger['successor_contract_references']
        self.assertEqual({x['assignment'] for x in nexts},{'P007','P011','P018'})
        self.assertTrue(all(x['version']=='0.2.0' and x['admission']=='PROPOSED_NOT_ADMITTED' for x in nexts))
        for p in schemas+[x[k] for x in refs+nexts for k in ('contract','module')]:
            self.assertRegex(p['sha256'],r'^[0-9a-f]{64}$')
            self.assertNotIn('..',Path(p['path']).parts)
    def test_installed_and_prepared_are_distinct(self):
        s=self.ledger['sources'];a=s['installed_v0_3'];b=s['prepared_v0_4']
        self.assertEqual((a['successful_directed_pairs'],a['declared_directed_pairs'],a['tests_passed']),(62,65,861))
        self.assertEqual((b['proposed_graph_pairs'],b['new_real_pairs'],b['tests_passed']),(62,0,986))
        self.assertFalse(b['successors_admitted']);self.assertEqual(b['windows_installation'],'UNCONFIRMED')
        self.assertEqual(s['frozen_source_capture']['native_contract_adoption_count'],0)
        self.assertEqual(s['frozen_source_capture']['upstream_index']['sha256'],'b5185c6e79050a05210c9f7508c788d7708b186d7a8decb2b765a561a3228a8f')
        self.assertEqual(s['frozen_source_capture']['ecosystem_catalog']['sha256'],'e26a3388ac1531936b3dcac4f99a3f95f057613c8c54118ba5f920cfc8615783')
    def test_gate_not_promoted(self):
        c=self.ledger['campaign'];self.assertEqual((c['scope_contexts'],c['native_blocked_contexts']),(81,81))
        self.assertEqual({g['id'] for g in c['gates']},{f'I{i:03}' for i in range(1,7)})
        self.assertEqual(self.ledger['release_admission'],'BLOCKED')
        self.assertFalse(self.ledger['native_effect'])
        for row in self.ledger['native_qualification_references']:
            self.assertIsNone(row['native_contract']);self.assertIsNone(row['permission_receipt'])
        self.assertEqual(len(self.ledger['native_qualification_references']),9)
    def test_generated_inventory_and_observation_view(self):
        self.assertEqual((INV/'repositories.md').read_text(encoding='utf-8'),render(ROOT))
        section='\n'.join(render_unselected_local(self.additional['unselected_local_snapshot_observations']))
        nav=(ROOT/'docs/guide/portfolio.md').read_text(encoding='utf-8')
        self.assertIn(section,nav);self.assertNotIn(self.row['local_root'],nav)
        bad=copy.deepcopy(self.row);bad['code_capture_authority']=True
        with self.assertRaises(ValueError):render_unselected_local([bad])
    def test_new_document_links(self):
        doc=ROOT/'docs/2-Technical-Reference/40-integration/orkestra/README.md'
        for target in re.findall(r'\]\(([^)]+)\)',doc.read_text(encoding='utf-8')):
            self.assertTrue((doc.parent/target).is_file(),target)
        for name in ('README.md','AGENTS.md','docs/status/current.md','docs/2-Technical-Reference/10-system/authority-map.md','docs/2-Technical-Reference/40-integration/contract-map.md'):
            self.assertIn('OrKestra',(ROOT/name).read_text(encoding='utf-8'))
if __name__=='__main__':unittest.main()
