"""Test documentary scope, not native owner qualification."""
import json
from pathlib import Path
import unittest

ROOT=Path(__file__).resolve().parents[1]
LEDGER='docs/inventory/orkestra-workflow-navigation-observation-2026-12-29.v1.json'

class NavigationObservation(unittest.TestCase):
    def setUp(self):
        self.r=json.loads((ROOT/LEDGER).read_text(encoding='utf-8'))
    def test_source_counts(self):
        x=self.r['cross_reference_review']
        self.assertEqual(sum(x[k] for k in ('role_ids_matched','principles','operations','patterns','cases','examples','recipes')),303)
        self.assertEqual((x['baseline_decisions'],x['orkestra_models_with_workflow_refs'],x['p019_source_role_pins_matched']),(595,309,100))
    def test_prior_observation_distinct(self):
        self.assertEqual(self.r['prior_windows_operator_observation']['prior_wiki_files_matched'],10)
        p=self.r['navigation_pack']
        self.assertIn('NOT_YET_OBSERVED',p['status'])
        self.assertFalse(p['native_windows_gui_and_browser_launch_verified'])
    def test_no_gate_promotion(self):
        for key in ('native_effect','git_operation_authority','publication_authority'):
            self.assertIs(self.r[key],False)
        self.assertIsNone(self.r['owner_adoption'])
        self.assertEqual(self.r['native_handoff'],'blocked')
        self.assertEqual(self.r['release_admission'],'blocked')
    def test_documentation_entry(self):
        p=ROOT/'docs/2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md'
        s=p.read_text(encoding='utf-8')
        self.assertIn('#W071/D03/orkestra',s)
        self.assertIn('Alt+Tab',s)
        self.assertIn(Path(LEDGER).name,s)
        self.assertFalse(self.r['documentation']['c0_current_target_corpus_modified'])
