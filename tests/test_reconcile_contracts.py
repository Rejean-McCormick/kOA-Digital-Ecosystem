import tempfile
from pathlib import Path
import unittest
import sys
from collections import Counter
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
from scripts.reconcile_contracts import safe_file, declared, ROOT, digest
import json


class OwnerChecks(unittest.TestCase):
    def test_registry_identity(self):
        root=ROOT/'docs/inventory'
        review=json.loads((root/'reference-drift-2026-12-22.json').read_bytes())
        self.assertEqual(review['status'],'UNAPPROVED')
        p=root/'contract-registry.v1.json'
        self.assertEqual(review['registry_sha256'],digest(p))
        c=Counter(k for k,_,_ in declared(json.loads(p.read_bytes())))
        self.assertEqual(c,dict(files=53,copies=20,owner_catalogs=2,references=5,additional=23))
        self.assertEqual(len(review['references']),4)

    def test_only_paths_inside_mapped_owner(self):
        with tempfile.TemporaryDirectory() as tmp:
            root=Path(tmp).resolve()
            for name in ('x/../z','/root','x/./y',r'x\f','C:/x','.git/config'):
                with self.assertRaises(ValueError):
                    safe_file(root,'C:/mycode/demo',name)
            self.assertEqual(safe_file(root,'C:/mycode/demo','docs/one.md'),root/'demo/docs/one.md')
