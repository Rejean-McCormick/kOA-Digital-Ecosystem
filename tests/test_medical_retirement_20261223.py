"""Retired identities preserve dated evidence but never current lifecycle eligibility."""
import json
import unittest
from pathlib import Path
from scripts.render_repository_inventory import render

INV=Path(__file__).resolve().parents[1]/'docs/inventory'
RETIRED={'Rejean-McCormick/MediKristal','Rejean-McCormick/MediKristal-LevelUpDiag-'}

class MedicalRetirement(unittest.TestCase):
    def test_policy_retires_both_exact_identities(self):
        policy=json.loads((INV/'documentary-sources.v1.json').read_text(encoding='utf-8'))
        by={r['catalog_identity']:r for r in policy['observations']}
        for n in RETIRED:
            self.assertEqual(by[n]['status'],'archived')
            self.assertFalse(by[n]['publication_authority'])
            self.assertFalse(by[n]['qualification_authority'])
        canonical=json.loads((INV/'repositories.json').read_text(encoding='utf-8'))
        additional=json.loads((INV/'additional-repositories.v1.json').read_text(encoding='utf-8'))
        rows=canonical+additional['repositories']
        self.assertEqual({r['github_repo'] for r in rows if r.get('lifecycle')=='retired'},RETIRED)
        self.assertEqual(sum(by.get(r['github_repo'],{}).get('status')!='archived' for r in canonical),54)
        self.assertEqual(sum(by.get(r['github_repo'],{}).get('status')!='archived' for r in additional['repositories']),30)
        self.assertEqual(sum(by.get(r['github_repo'],{}).get('status')!='archived' and r.get('selectable') is not False for r in additional['repositories']),29)
        self.assertEqual(render(INV.parents[1]),(INV/'repositories.md').read_text(encoding='utf-8'))
