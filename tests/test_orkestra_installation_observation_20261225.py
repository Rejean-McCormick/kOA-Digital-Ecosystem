"""C0 snapshot observation checks, not qualification."""
import json, unittest
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
class Observation(unittest.TestCase):
    def setUp(self):
        self.x=json.loads((ROOT/"docs/inventory/orkestra-installation-observation-2026-12-25.v1.json").read_text(encoding="utf-8"))
    def test_snapshot_evidence(self):
        self.assertEqual(self.x["source_snapshots"]["orkestra"]["matched_previous_staged_installation_byte_pins"],3534)
        self.assertEqual(self.x["source_snapshots"]["c0"]["matched_previous_patch_and_baseline_byte_pins"],421)
        for s in self.x["source_snapshots"].values(): self.assertRegex(s["sha256"],r"^[0-9a-f]{64}$")
        self.assertFalse(self.x["source_snapshots"]["c0"]["target_corpus_present"])
    def test_validation_scope(self):
        l=self.x["local_revalidation"]
        self.assertEqual(l["total_tests_passed"], l["python_tests_passed"]+l["node_tests_passed"])
        self.assertEqual((l["original_successful_pairs"],l["original_directed_pairs"],l["proposed_graph_pairs"],l["new_real_pairs"]),(62,65,62,0))
        self.assertFalse(l["successors_admitted"])
        self.assertEqual(l["windows_execution_transcript"],"not supplied")
    def test_no_gate_promotion(self):
        self.assertEqual(self.x["release_admission"],"BLOCKED")
        for k in ("native_effect","publication_authority","qualification_authority","git_operation_authority","code_capture_authority"):
            self.assertIs(self.x[k],False)
        self.assertEqual(self.x["I001_follow_up"]["roles_pending_domain_rights_and_admission_review"],100)
        self.assertEqual(self.x["I001_follow_up"]["remaining_manual_correlation_gaps"],0)
    def test_previous_record_preserved(self):
        old=json.loads((ROOT/self.x["previous_observation"]).read_text(encoding="utf-8"))
        self.assertEqual(old["sources"]["prepared_v0_4"]["windows_installation"],"UNCONFIRMED")
        self.assertEqual(old["release_admission"],"BLOCKED")
if __name__=="__main__":unittest.main()
