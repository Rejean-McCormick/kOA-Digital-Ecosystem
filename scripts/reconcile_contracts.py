"""Compare the partial catalogue with actual owner bytes. Read-only, no adoption."""
import argparse
import hashlib
import json
from pathlib import Path, PureWindowsPath
import re
from collections import Counter

ROOT = Path(__file__).resolve().parents[1]


def digest(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


def declared(registry):
    for item in registry['contracts']:
        for category in ('files','copies'):
            for f in item[category]:
                yield category, f['repo'], f
    for category in ('owner_catalogs','references'):
        for f in registry[category]:
            yield category, f['repo'], f
    for item in registry['additional_owner_candidates']:
        for f in item['files']:
            yield 'additional', item['observed_repository'], f


def safe_file(root, location, path):
    rel = PureWindowsPath(location).relative_to(PureWindowsPath('C:/mycode'))
    parts = (*rel.parts, *path.split('/'))
    target = root
    for name in parts:
        if (name.casefold() == '.git' or name in ('.','..','') or name.endswith(('.', ' '))
                or not re.fullmatch(r'[a-zA-Z0-9._+ -]+', name)):
            raise ValueError('Invalid inventory path')
        target = target / name
        if target.is_symlink() or getattr(target,'is_junction',lambda:False)():
            raise ValueError('Linked inventory member')
    if not target.resolve().is_relative_to(root):
        raise ValueError('Invalid owner path')
    return target


def reconcile(portfolio, root=ROOT):
    base = portfolio.resolve(strict=True)
    inventory = root / 'docs/inventory'
    def read(name):
        return json.loads((inventory/name).read_bytes())
    review = read('reference-drift-2026-12-22.json')
    if (review['status'] != 'UNAPPROVED' or review['registry_sha256'] != digest(inventory/'contract-registry.v1.json')):
        raise ValueError('Catalogue changed since the review inventory')
    mapping = {}
    for r in read('repositories.json') + read('additional-repositories.v1.json')['repositories']:
        name = r['github_repo']
        if name in mapping:
            raise ValueError('Duplicate owner')
        mapping[name] = r['local_root']
    observed = dict(review['references'])
    rows = []
    for category, owner, item in declared(read('contract-registry.v1.json')):
        path = item['path']
        p = safe_file(base, mapping[owner], path)
        seen = digest(p) if p.is_file() else None
        status = 'MISSING' if not seen else ('MATCH' if seen == item['sha256'] else 'UNEXPECTED_CHANGE')
        if category == 'references' and path in observed:
            pair = observed.pop(path)
            if pair['owner'] != owner or pair['baseline'] != item['sha256']:
                raise ValueError('Review for different owner or baseline')
            if seen == pair['observed'] and seen != pair['baseline']:
                status = 'REVIEW_REQUIRED'
        rows.append(dict(group=category,owner=owner,path=path,status=status,
                         expected=item['sha256'],actual=seen))
    if observed or len(rows) != review['entries']:
        raise ValueError('Inconsistent inventory')
    return rows


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('portfolio', type=Path)
    parser.add_argument('--json', action='store_true')
    args = parser.parse_args()
    rows = reconcile(args.portfolio)
    counts = Counter(r['status'] for r in rows)
    if args.json:
        print(json.dumps({'qualification':'NOT_EVALUATED','counts':counts,'rows':rows},indent=2))
    else:
        for r in rows:
            if r['status'] != 'MATCH':
                print(r['status'], r['owner'], r['path'])
        print(len(rows), 'references', dict(counts), 'NOT_EVALUATED')
    if counts['MISSING'] or counts['UNEXPECTED_CHANGE']:
        return 1
    return 2 if counts['REVIEW_REQUIRED'] else 0


if __name__ == '__main__':
    raise SystemExit(main())
