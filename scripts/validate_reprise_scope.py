"""Compare the C0 inventory with an extracted SmartDump, without changing the selection."""
import argparse
import json
from pathlib import Path, PureWindowsPath
from zipfile import ZipFile, BadZipFile

ROOT = Path(__file__).resolve().parents[1]


def unique(rows, field):
    data = {}
    for row in rows:
        key = row[field].casefold()
        if not key or key in data:
            raise ValueError('Duplicate or empty identity | ' + key)
        data[key] = row
    return data


def inspect(manifest, inventory):
    data = json.loads(manifest.read_bytes())
    expected = unique(json.loads(inventory.read_bytes()), 'github_repo')
    if not expected:
        raise ValueError('Empty C0 inventory')
    selected = unique(data['plan']['code'], 'repository')
    missing = unique([r for r in data['plan']['missing'] if r.get('repository')], 'repository')
    artifacts = unique([r for r in data['artifacts'] if r.get('zip')], 'zip')
    requested = {name.casefold() for name in data['plan'].get('selected_repositories', [])}
    if selected.keys() & missing.keys():
        raise ValueError('Identity both present and missing')
    results = []
    for key, item in sorted(expected.items()):
        row = selected.get(key)
        status = 'PRESENT'
        if not row:
            status = 'NO_ACCESSIBLE_ROOT' if key in missing else 'NOT_SELECTED'
            if key in requested and key not in missing:
                status = 'REQUESTED_BUT_MISSING'
        else:
            filename = row['id'] + '_Code_snapshot.zip'
            artifact = artifacts.get(filename.casefold())
            if PureWindowsPath(filename).name != filename or ':' in filename:
                raise ValueError('Invalid archive name')
            path = manifest.parent / filename
            if 'selected_repositories' in data['plan'] and key not in requested:
                status = 'OUTSIDE_SELECTION'
            elif row['register'] != 'repositories.json':
                status = 'WRONG_REGISTER'
            elif not artifact or not path.is_file() or path.is_symlink():
                status = 'MISSING_ARCHIVE'
            elif PureWindowsPath(artifact['root']) != PureWindowsPath(row['root']):
                status = 'ROOT_MISMATCH'
            elif any(artifact[k] for k in ('scan_errors','changed_during_export','large_files_omitted')):
                status = 'INCOMPLETE'
            else:
                try:
                    with ZipFile(path) as z:
                        names = [i.filename.casefold() for i in z.infolist() if not i.is_dir()]
                        if len(names) != len(set(names)) or names.count('smartdump_index.txt') != 1:
                            status = 'AMBIGUOUS_OR_MISSING_INDEX'
                        elif len(names) != artifact['files'] + 1 or artifact['files'] <= 0:
                            status = 'COUNT_MISMATCH'
                        elif key == 'rejean-mccormick/koa-digital-ecosystem' and not {
                                'docs/target/README.md','docs/target/portfolio.v1.json',
                                'docs/target/boundaries.v1.json','docs/target/public-architecture.v1.json'
                                } <= {i.filename for i in z.infolist() if i.file_size > 0}:
                            status = 'MISSING_C0_DOCUMENTS'
                        elif z.testzip() is not None:
                            status = 'CRC_ERROR'
                except BadZipFile:
                    status = 'INVALID_ARCHIVE'
        results.append((item['github_repo'], status))
    for key, row in sorted(selected.items()):
        if key not in expected and row['register'] == 'repositories.json':
            results.append((row['repository'], 'UNEXPECTED_C0'))
    return results


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('manifest', type=Path)
    parser.add_argument('--inventory', type=Path, default=ROOT / 'docs/inventory/repositories.json')
    args = parser.parse_args()
    results = inspect(args.manifest, args.inventory)
    for repo, status in results:
        print(f'{status:32} {repo}')
    return int(any(status != 'PRESENT' for repo, status in results))


if __name__ == '__main__':
    raise SystemExit(main())
