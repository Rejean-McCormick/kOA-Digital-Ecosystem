"""Regression tests for dated capture identity and Daat wiki mirror coverage."""
import copy
import json
from pathlib import Path
import tempfile
import unittest

from scripts import render_target_wiki as wiki
from scripts import validate_documentation_audit as audit

ROOT = Path(__file__).resolve().parents[1]


class HistoricalInventoryTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.paths = ('docs/inventory/repositories.json', audit.LEDGER, audit.AUDIT)
        self.objects = {}
        for rel in self.paths:
            self.objects[rel] = json.loads((ROOT / rel).read_text('utf-8'))
            (self.root / rel).parent.mkdir(parents=True, exist_ok=True)
        self.write()

    def write(self):
        for rel, obj in self.objects.items():
            (self.root / rel).write_text(json.dumps(obj), encoding='utf-8')

    def row(self, slug):
        return next(r for r in self.objects[audit.LEDGER]['repositories']
                    if r['repository'] == 'Rejean-McCormick/' + slug)

    def owner(self, slug):
        return next(r for r in self.objects[self.paths[0]]
                    if r['github_repo'] == 'Rejean-McCormick/' + slug)

    def test_current_inventory_and_historical_captures_are_compatible(self):
        before = [(self.root / p).read_bytes() for p in self.paths]
        self.assertEqual(audit.validate(self.root), [])
        self.assertEqual(before, [(self.root / p).read_bytes() for p in self.paths])

    def test_cannot_relabel_historical_medical_capture(self):
        self.row('MediKristal')['repository'] = 'Rejean-McCormick/Klinik'
        self.write()
        self.assertIn('55-snapshot ledger scope/identity mismatch', audit.validate(self.root))

    def test_iconik_capture_path_cannot_be_rewritten(self):
        self.row('Iconik')['declared_source_root'] = self.owner('Iconik')['local_root']
        self.write()
        self.assertIn('Rejean-McCormick/Iconik: source_root mismatch', audit.validate(self.root))

    def test_unrecorded_iconik_move_is_rejected(self):
        self.owner('Iconik')['local_root'] = r'C:\other\Iconik'
        self.write()
        self.assertIn('Rejean-McCormick/Iconik: source_root mismatch', audit.validate(self.root))

    def test_unrecorded_klinik_path_is_rejected(self):
        self.owner('Klinik')['local_root'] = r'C:\other\Klinik'
        self.write()
        self.assertIn('55-snapshot ledger scope/identity mismatch', audit.validate(self.root))

    def test_retired_capture_is_still_validated(self):
        row = self.row('MediKristal')
        row.update(declared_source_root=r'C:\fake', snapshot_sha256='bad',
                   index_sha256='bad', tests_executed='PASS', git_revision='fabricated',
                   captured_at_local='2030-01-01T00:00:00', reported_file_count=0)
        self.write()
        issues = audit.validate(self.root)
        for message in ('source_root mismatch', 'bad snapshot hash', 'bad index hash',
                        'unsupported qualification or commit claim', 'wrong capture date', 'invalid file count'):
            self.assertIn('Rejean-McCormick/MediKristal: ' + message, issues)

    def test_duplicate_inventory_owner_rejected(self):
        self.objects[self.paths[0]].append(copy.deepcopy(self.owner('Iconik')))
        self.write()
        self.assertIn('55-owner canonical inventory scope/identity mismatch', audit.validate(self.root))


class DaatWikiTests(unittest.TestCase):
    def setUp(self):
        tmp = tempfile.TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.root = Path(tmp.name)
        self.put('docs/target/README.md', '[Authority](daat/authority-and-handoffs.md#handoffs)')
        self.put('docs/target/daat/authority-and-handoffs.md', '[Home](../README.md)\n[Contract](contract.json)')
        self.put('docs/target/daat/contract.json', '{}')
        self.put('docs/target/daat/nested/guide.md', '[Authority](../authority-and-handoffs.md)')
        self.put('docs/status/current.md', '# Status')
        self.put('docs/inventory/README.md', '# Inventory')
        self.put('docs/ai/OPERATIONS.md', '# AI operations manual')

    def put(self, rel, content):
        p = self.root / rel
        p.parent.mkdir(parents=True, exist_ok=True)
        p.write_text(content, encoding='utf-8')

    def test_actual_failing_path_and_nested_daat_are_mirrored(self):
        pages = wiki.render(self.root)
        self.assertEqual(wiki.validate_pages(pages), [])
        self.assertEqual(len(pages), 6)
        self.assertIn('[Authority](Daat-authority-and-handoffs#handoffs)', pages['Final-System.md'])
        self.assertIn('[Home](Final-System)', pages['Daat-authority-and-handoffs.md'])
        self.assertIn('[Authority](Daat-authority-and-handoffs)', pages['Daat-nested-guide.md'])
        self.assertIn('/blob/main/docs/target/daat/contract.json', pages['Daat-authority-and-handoffs.md'])
        self.assertEqual(pages, wiki.render(self.root))

    def test_duplicate_flat_names_still_fail(self):
        self.put('docs/target/daat/nested-guide.md', '# Duplicate')
        with self.assertRaisesRegex(ValueError, 'Duplicate case-insensitive'):
            wiki.render(self.root)

    def test_broken_links_still_fail(self):
        self.put('docs/target/daat/authority-and-handoffs.md', '[Missing](unknown.md)')
        with self.assertRaisesRegex(ValueError, 'Broken canonical link'):
            wiki.render(self.root)

    def test_unknown_family_not_silently_ignored(self):
        self.put('docs/target/unregistered/readme.md', '# Unknown')
        with self.assertRaisesRegex(ValueError, 'Not a wiki mirror source'):
            wiki.render(self.root)

    def test_existing_names_unchanged(self):
        for rel, expected in (
            ('docs/target/README.md', 'Final-System'),
            ('docs/target/functional-chains/README.md', 'Functional-Chains'),
            ('docs/target/functional-chains/chains/FC-01-research-and-acquisition.md', 'FC-01-research-and-acquisition'),
            ('docs/status/current.md', 'Implementation-Status'),
            ('docs/inventory/README.md', 'Repository-Inventory'),
        ):
            self.assertEqual(wiki.page_name(Path(rel)), expected)


if __name__ == '__main__':
    unittest.main()
