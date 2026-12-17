"""Dated additional owner observation checks; never a product qualification."""
import copy
import json
from pathlib import Path
import shutil
import sys
import tempfile
import unittest

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT/'scripts'))
from render_repository_inventory import render
from validate_contract_registry import validate_additional

class AdditionalApplications(unittest.TestCase):
    def test_reconciliation_and_display(self):
        self.assertEqual(validate_additional(ROOT), 19)
        inv=ROOT/'docs/inventory'
        data=json.loads((inv/'additional-repositories.v1.json').read_bytes())
        kor=next(r for r in data['repositories'] if r['github_repo']=='Rejean-McCormick/Kor')
        self.assertEqual(kor['scope'],'PUBLIC')
        self.assertEqual(kor['status'],'github_verified_local_origin_unverified')
        self.assertEqual(kor['local_git_marker'],r'C:\mycode\Kor\kor\.git')
        diag=next(r for r in data['repositories'] if r['github_repo']=='Rejean-McCormick/KorDiag')
        self.assertEqual(diag['status'],'github_verified_local_origin_unverified')
        self.assertEqual(diag['scope'],'PUBLIC')
        self.assertIn('https://github.com/Rejean-McCormick/KorDiag',render(ROOT))
        self.assertIn('https://github.com/Rejean-McCormick/Kor',render(ROOT))
        self.assertEqual(render(ROOT),(inv/'repositories.md').read_text(encoding='utf8'))
        ports=json.loads((ROOT/'config/local-dev-ports.v1.json').read_bytes())
        observed={x['system']:x for x in ports['unresolved_observations']}
        for name,port in {'kor-service':8080,'kor-koali-service':8305,'khorus':4173,'inkuisite':8871}.items():
            self.assertEqual(observed[name]['port'],port)
            self.assertIn('NOT_ALLOCATED',observed[name]['status'])
            self.assertNotIn(name,{x['id'] for x in ports['services']})
        self.assertEqual(ports['decision_status'],'proposed')

    def test_tampered_candidate_rejected(self):
        with tempfile.TemporaryDirectory() as tmp:
            tmp=Path(tmp)
            shutil.copytree(ROOT/'docs/inventory',tmp/'docs/inventory')
            p=tmp/'docs/inventory/contract-registry.v1.json'
            cat=json.loads(p.read_bytes())
            def check(mut):
                d=copy.deepcopy(cat)
                mut(d['additional_owner_candidates'][0])
                p.write_text(json.dumps(d),encoding='utf8')
                with self.assertRaises(ValueError): validate_additional(tmp)
            check(lambda c:c['files'][0].update(sha256='0'*64))
            check(lambda c:c.update(qualification='QUALIFIED'))
            check(lambda c:c.update(observed_repository='Unknown/kor'))

if __name__=='__main__':
    unittest.main()
