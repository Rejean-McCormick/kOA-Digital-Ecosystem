import json
import hashlib
import unittest
from pathlib import Path
from tempfile import TemporaryDirectory
from zipfile import ZipFile
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from scripts.validate_reprise_scope import inspect
from scripts.validate_contract_registry import validate


class Scope(unittest.TestCase):
    def setUp(self):
        directory = TemporaryDirectory()
        self.addCleanup(directory.cleanup)
        self.root = Path(directory.name)
        self.inv = self.root / 'docs/inventory'
        self.inv.mkdir(parents=True)
        self.repos = self.inv / 'repositories.json'
        self.repos.write_text(json.dumps([{'github_repo': 'org/kOA-Digital-Ecosystem'}]))
        self.m = self.root / 'manifest.json'
        name = 'c0_Code_snapshot.zip'
        self.row = dict(id='c0', repository='org/kOA-Digital-Ecosystem', register='repositories.json', root='c0')
        self.data = dict(plan=dict(code=[self.row], missing=[]), artifacts=[
            dict(zip=name, root='c0', files=1, scan_errors=[], changed_during_export=[], large_files_omitted=[])])
        self.z = self.root / name
        with ZipFile(self.z, 'w') as z:
            z.writestr('a', 'content')
            z.writestr('SMARTDUMP_INDEX.txt','index')

    def result(self):
        self.m.write_text(json.dumps(self.data))
        return inspect(self.m, self.repos)[0][1]

    def test_equal_totals_cannot_replace_identity(self):
        self.assertEqual(self.result(),'PRESENT')
        self.row['repository'] = 'org/other'
        self.assertEqual(self.result(), 'NOT_SELECTED')

    def test_mixed_inventory_and_selection(self):
        self.data['plan']['missing'].append({'id':'volume'})
        self.data['artifacts'].append({'zip':None,'root':'other'})
        self.assertEqual(self.result(),'PRESENT')
        self.data['plan']['selected_repositories']=['org/other']
        self.assertEqual(self.result(),'OUTSIDE_SELECTION')

    def test_absent_or_ambiguous_archive(self):
        with ZipFile(self.z, 'a') as z:
            z.writestr('SmartDump_Index.txt', 'duplicate')
        self.assertEqual(self.result(), 'AMBIGUOUS_OR_MISSING_INDEX')
        self.z.unlink()
        self.assertEqual(self.result(), 'MISSING_ARCHIVE')

    def test_all_mismatches_reported_without_rewriting_pins(self):
        owner = self.row['repository']
        refs = [dict(repo=owner, path=p, sha256=hashlib.sha256(b'ok').hexdigest())
                for p in ('one.md', 'two.md')]
        registry = dict(format='koa.contract-registry.v1', qualification='NOT_EVALUATED',
                        coverage='PARTIAL', classification='OBSERVED_SNAPSHOT_CANDIDATE',
                        contracts=[], owner_catalogs=[], references=refs)
        path = self.inv / 'contract-registry.v1.json'
        path.write_text(json.dumps(registry))
        (self.root/'one.md').write_bytes(b'other')
        with self.assertRaises(ValueError) as err:
            validate(self.root)
        for ref in refs:
            self.assertIn(ref['path'], str(err.exception))
            (self.root/ref['path']).write_bytes(b'ok')
        self.assertEqual(validate(self.root), 0)
        self.assertEqual(json.loads(path.read_bytes()), registry)
