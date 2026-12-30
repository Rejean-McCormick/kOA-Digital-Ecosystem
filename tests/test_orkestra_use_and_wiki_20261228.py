"""C0 documentary follow-up: local design use is not operational admission."""
import copy
import hashlib
import json
import unittest
from pathlib import Path
from scripts.render_repository_inventory import render
from scripts.render_ecosystem_guide import render_unselected_local

ROOT = Path(__file__).resolve().parents[1]
INV = ROOT / 'docs/inventory'
DOC = ROOT / 'docs/2-Technical-Reference/40-integration/orkestra'
LEDGER = 'orkestra-use-and-wiki-observation-2026-12-28.v1.json'
FLAGS = ('code_capture_authority', 'git_operation_authority',
         'publication_authority', 'qualification_authority')


class OrKestraUseWiki(unittest.TestCase):
    def setUp(self):
        self.record = json.loads((INV / LEDGER).read_text(encoding='utf-8'))
        self.reg = json.loads((INV / 'additional-repositories.v1.json').read_text(encoding='utf-8'))
        self.row = next(r for r in self.reg['unselected_local_snapshot_observations']
                        if r['id'] == 'LocalSnapshot/OrKestra')

    def test_practical_library_counts_not_admissions(self):
        x = self.record['inventory']
        self.assertEqual(x['role_labs'] + x['environment_packs'] + x['starter_packs'], 143)
        self.assertEqual(x['total_packs'], x['bindings'])
        self.assertEqual(sum(x[k] for k in ('role_models','environment_models','starter_models')), 309)
        self.assertEqual(x['roles_admitted'], 0)
        self.assertIsNone(x['native_workflow_count'])
        self.assertFalse(x['catalogue_groups_are_canonical_roles'])

    def test_distinct_wiki_and_source_checkouts(self):
        w = self.record['wiki']
        self.assertEqual(w['local_root'], self.row['local_root'] + '.wiki')
        self.assertEqual(w['local_root'], r'C:\mycode\kOA_Digital_Ecosystem\OrKestra.wiki')
        self.assertEqual(w['github_url'], self.record['source_repository']['github_url'] + '/wiki')
        self.assertFalse(w['checkout_inspected'])
        self.assertFalse(w['remote_publication_verified'])
        self.assertFalse(w['canonical_c0_target_mirror'])
        self.assertEqual(len(w['prepared_english_archive']['pages']), 10)
        f = self.row['documentary_checkout_follow_up']
        self.assertEqual(f['ledger'], 'docs/inventory/' + LEDGER)
        self.assertEqual(f['wiki']['local_root'], w['local_root'])
        self.assertIsNone(self.row['github_repo'])
        self.assertEqual(len(self.reg['local_snapshot_repositories']), 11)
        self.assertEqual(len(json.loads((INV/'repositories.json').read_text(encoding='utf-8'))),55)
        for k in FLAGS:
            self.assertIs(f[k], False)
            self.assertIs(self.row[k], False)
        for r in self.reg['local_snapshot_repositories'] + self.reg['repositories']:
            self.assertNotIn(r.get('local_root'), (w['local_root'],self.row['local_root']))

    def test_generated_documentary_discovery(self):
        text = render(ROOT)
        self.assertEqual(text, (INV/'repositories.md').read_text(encoding='utf-8'))
        self.assertIn(self.record['wiki']['local_root'], text)
        guide = (ROOT/'docs/guide/portfolio.md').read_text(encoding='utf-8')
        self.assertIn('\n'.join(render_unselected_local([self.row])), guide)
        self.assertIn(self.record['wiki']['github_url'], guide)
        self.assertNotIn(self.record['wiki']['local_root'], guide)
        bad = copy.deepcopy(self.row)
        bad['documentary_checkout_follow_up']['git_operation_authority'] = True
        with self.assertRaises(ValueError):
            render_unselected_local([bad])

    def test_lab_evidence_does_not_promote(self):
        x = self.record['local_qualification']
        p = x['I004_P006']
        self.assertTrue(p['backend_dependency_lock_replay_verified'])
        self.assertTrue(p['lab_signature_verified'])
        self.assertFalse(p['owner_release_signature'])
        self.assertIsNone(p['independent_qualification_receipt'])
        self.assertIsNone(p['effect_authorization_receipt'])
        self.assertFalse(p['native_effect'])
        self.assertEqual(p['native_handoff'],'blocked')
        self.assertEqual(p['release_admission'],'blocked')
        self.assertEqual(x['P006_documentary_declarations']['authority_verification'],
                         'unverified_operator_declarations')
        self.assertEqual(x['I001']['pending_role_admissions'],100)
        self.assertFalse(x['I003']['v0_4_successors_admitted'])
        self.assertEqual(x['I006'],'BLOCKED')

    def test_immutable_historical_sources(self):
        # Git autocrlf may change checkout line endings; the canonical LF bytes
        # and the original recorded pins remain unchanged.
        for name, digest in self.record['prior_c0_records'].items():
            raw = (ROOT / name).read_bytes().replace(b'\r\n', b'\n')
            if name == 'AGENTS.md':
                # The 30 December supplement starts after the original pinned file.
                raw = raw.partition(b'\n<!-- koa-c0-navigation-20261230:begin -->\n')[0]
            self.assertEqual(hashlib.sha256(raw).hexdigest(), digest, name)
        d = json.loads((DOC/'p006-coordination-v0.1/owner-decision.json').read_text(encoding='utf-8'))
        self.assertEqual(d['contract_sha256'], self.record['local_qualification']['P006_documentary_declarations']['contract_sha256'])
        self.assertEqual(d['native_handoff'],'blocked')

    def test_current_entry_points(self):
        for rel in ('README.md','docs/guide/README.md','docs/index.md','docs/status/current.md',
                    'docs/wiki/README.md','docs/ai/AI_CONTEXT.md','docs/ai/INDEX.md'):
            self.assertIn('orkestra/USE-AND-DOCUMENTATION.md', (ROOT/rel).read_text(encoding='utf-8'))
        self.assertTrue((DOC/'USE-AND-DOCUMENTATION.md').is_file())

if __name__ == '__main__':
    unittest.main()
