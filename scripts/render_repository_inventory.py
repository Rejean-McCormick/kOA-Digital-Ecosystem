#!/usr/bin/env python3
"""Regenerate the canonical repository identity view (never live-Git evidence)."""
from __future__ import annotations
import argparse
import json
from pathlib import Path, PureWindowsPath

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / 'docs/inventory/repositories.json'
OUTPUT = ROOT / 'docs/inventory/repositories.md'


def _offline_observation(row: dict) -> str:
    """Offline source observation is documentary metadata, not remote verification."""
    observed = row.get('latest_snapshot_observation')
    if not isinstance(observed, dict):
        return '—'
    if observed.get('status') != 'OBSERVED_SNAPSHOT':
        raise ValueError('Unexpected offline observation status')
    date = observed.get('date', '')
    ledger = observed.get('ledger', '')
    if (not isinstance(date, str) or not isinstance(ledger, str) or
            not ledger.startswith('docs/inventory/') or
            not ledger.endswith('.json') or
            '/' in ledger[len('docs/inventory/'):]):
        raise ValueError('Invalid offline observation reference')
    return f'{date} · [offline record]({ledger[len("docs/inventory/"):]})'


def render(root: Path = ROOT) -> str:
    inventory = json.loads((root/'docs/inventory/repositories.json').read_text(encoding='utf-8'))
    policy_path = root/'docs/inventory/documentary-sources.v1.json'
    policy = json.loads(policy_path.read_text(encoding='utf-8')) if policy_path.is_file() else {'observations': []}
    retired = {r['catalog_identity'].casefold() for r in policy['observations'] if r['status'] == 'archived'}
    active = sum(r['github_repo'].casefold() not in retired for r in inventory)
    lines = [
        '# kOA repository identity inventory', '',
        '> **Generated file:** edit `repositories.json` and run `python scripts/render_repository_inventory.py`.',
        '> Snapshot-derived local roots and offline records do not verify Git remote, HEAD, public visibility, integration or deployment.', '',
        f'**Repositories in the historical/current C0 perimeter:** {len(inventory)}; selectable: {active}.',
        'Source-of-truth for this list: [`repositories.json`](repositories.json).',
        'Offline code snapshot digests: [`code-snapshots-53.v1.json`](code-snapshots-53.v1.json).',
        'Separate companion engineering repositories: [Doc Server, kOA-Diag and GitHub Audit](ECOSYSTEM_TOOLING.md). [Public audit dashboard](https://rejean-mccormick.github.io/kOA-Graph/index.html#validations).', '',
        '| Repository | Declared verification status | Reported local checkout root | Latest offline source evidence |',
        '|---|---|---|---|',
    ]
    for row in sorted(inventory, key=lambda x: x['github_repo'].lower()):
        repo = row['github_repo']
        status = 'retired (historical only)' if repo.casefold() in retired else row['status']
        slug = repo.split('/')[-1].replace('|', r'\|')
        rootpath = row['local_root'].replace('|', r'\|')
        wiki = row.get('wiki')
        wiki_suffix = f' · [Wiki]({wiki["github_url"]})' if wiki else ''
        lines.append(f'| [{slug}]({row["github_url"]}){wiki_suffix} | `{status}` | `{rootpath}` | {_offline_observation(row)} |')
    additional_path = root / 'docs/inventory/additional-repositories.v1.json'
    if additional_path.is_file():
        additional = json.loads(additional_path.read_text(encoding='utf-8'))['repositories']
        seen = {row['github_repo'].casefold() for row in inventory}
        lines += [
            '', '## Additional registered repositories and wiki checkouts', '',
            'These identities are recorded separately from the current 55-role target baseline; no GitSink enrollment or architectural admission follows.', '',
            'Source: [`additional-repositories.v1.json`](additional-repositories.v1.json).', '',
            '| Repository | Reported local checkout root | Wiki / reported local path | Verification |',
            '|---|---|---|---|',
        ]
        for row in sorted(additional, key=lambda x: x['github_repo'].lower()):
            key = row['github_repo'].casefold()
            if key in seen:
                raise ValueError('Duplicate repository identity across inventories: ' + row['github_repo'])
            seen.add(key)
            wiki = row.get('wiki')
            wiki_cell = f'[{row["github_repo"].split("/")[-1]}.wiki]({wiki["github_url"]}) · `{wiki.get("local_home") or wiki["local_root"]}`' if wiki else '—'
            status = ('`retired (historical only)`' if key in retired else f'`{row["status"]}`') + (f'; wiki: `{wiki["status"]}`' if wiki else '')
            if row.get('latest_snapshot_observation'):
                status += f'; version `{row["observed_version"]}` · {_offline_observation(row)}'
            label = row["github_repo"].split("/")[-1]
            if row.get('github_identity_status') == 'INFERRED_CANDIDATE_UNVERIFIED':
                # Render a path declaration without turning the guessed remote into an actionable link.
                link = f'`{row["github_repo"]}` (candidate; remote unverified)'
                if wiki:
                    wiki_cell = f'`{label}.wiki` (candidate remote) · `{wiki["local_root"]}`'
                status += '; nonselectable; operator-reported local roots'
                source = row.get('source_observation', {})
                if source.get('status') == 'OBSERVED_SNAPSHOT':
                    status += f'; prepared source `{row["observed_version"]}` · [dated record]({Path(source["ledger"]).name})'
            else:
                link = f'[{label}]({row["github_url"]})' if row.get("github_url") else f'`{label}`'
            lines.append(f'| {link} | `{row["local_root"]}` | {wiki_cell} | {status} |')
        local = json.loads(additional_path.read_text(encoding='utf-8')).get('local_snapshot_repositories', [])
        if local:
            lines += ['', '### Additional local-only identities', '',
                      'Local-only IDs are not GitHub identities, GitSink entries or canonical roles. Only explicitly authorized roots are eligible for read-only code capture.', '',
                      '| Product | Local snapshot ID | Reported source root | Version / evidence | Code capture |',
                      '|---|---|---|---|---|']
            for row in sorted(local, key=lambda x: x['id'].casefold()):
                key = row['id'].casefold()
                if key in seen or row.get('github_repo') is not None or row.get('github_url') is not None:
                    raise ValueError('Invalid or duplicate local snapshot identity: ' + row['id'])
                seen.add(key)
                version = row['observed_version']
                authorization = 'Authorized · local only' if row.get('code_capture_authority') is True else 'Not authorized'
                lines.append(f'| {row["name"]} | `{row["id"]}` | `{row["local_root"]}` | `{version}` · {_offline_observation(row)} | {authorization} |')
        document = json.loads(additional_path.read_text(encoding='utf-8'))
        observed_local = document.get('unselected_local_snapshot_observations', [])
        if observed_local:
            lines += ['', '### Unselected local snapshot observations', '',
                      'Offline source observations only; not enrolled code roots or canonical roles. No automatic capture, Git operation, publication or qualification authority.', '',
                      '| Product | Local snapshot ID | Reported source root | Version / evidence |',
                      '|---|---|---|---|']
            for row in sorted(observed_local, key=lambda x: x['id'].casefold()):
                key = row['id'].casefold()
                if key in seen or row.get('github_repo') is not None or row.get('github_url') is not None or any(row.get(k) is not False for k in ('code_capture_authority','git_operation_authority','publication_authority','qualification_authority')):
                    raise ValueError('Invalid unselected local observation: '+row['id'])
                seen.add(key)
                lines.append(f'| {row["name"]} | {chr(96)}{row["id"]}{chr(96)} | {chr(96)}{row["local_root"]}{chr(96)} | {chr(96)}{row["observed_version"]}{chr(96)} · {_offline_observation(row)} |')
                follow = row.get('documentary_checkout_follow_up')
                if follow:
                    if any(follow.get(k) is not False for k in ('code_capture_authority', 'git_operation_authority', 'publication_authority', 'qualification_authority')):
                        raise ValueError('Unsafe documentary follow-up: ' + row['id'])
                    wiki = follow['wiki']
                    if wiki.get('status') != 'USER_REPORTED_PATH_REMOTE_UNVERIFIED':
                        raise ValueError('Unexpected wiki observation status')
                    lines.append(f'| {row["name"]} — documentary follow-up | Same unselected identity | `{wiki["local_root"]}` (Wiki only, reported) | [Source]({follow["github_url"]}) (historical operator report) · [Owner Wiki]({wiki["github_url"]}) (remote unverified) · [28 December record]({Path(follow["ledger"]).name}) |')
        anchor = PureWindowsPath(r'C:\mycode\01-Text_Based_Git')
        def text_root(row):
            try:
                return bool(PureWindowsPath(row['local_root']).relative_to(anchor).parts)
            except (KeyError, ValueError, TypeError):
                return False
        # Remote identity registration is deliberately separate from selected code roots.
        remote_rows = document.get('remote_identity_observations', [])
        if remote_rows:
            lines += ['', '## Additional GitHub identity observations (not selected checkouts)', '',
                      'Read-only remote identity metadata; no code-capture or Git operation authority. Reported paths are hints, not enrolled Git roots. Historical lifecycle and remote archive status are independent.', '',
                      '| Repository | Classification / GitHub state | Reported path (unverified) | Role |',
                      '|---|---|---|---|']
            for row in sorted(remote_rows, key=lambda x: x['github_repo'].casefold()):
                key = row['github_repo'].casefold()
                if key in seen or any(row.get(x) is not False for x in ('code_capture_authority', 'git_operation_authority', 'publication_authority', 'qualification_authority')):
                    raise ValueError('Duplicate or unsafe remote-only identity: ' + row['github_repo'])
                seen.add(key)
                label = row['github_repo'].split('/')[-1]
                state = 'Archived' if row['github_archived'] else 'Not archived'
                hint = row.get('reported_local_root')
                path_cell = f'`{hint}`' if hint else '—'
                role = row['role'].replace('|', r'\|')
                lines.append(f'| [{label}]({row["github_url"]}) | `{row["classification"]}` · {state} | {path_cell} | {role} |')
            lines += ['', 'Dated coverage: [GitHub owner reconciliation (2026-12-21)](github-owner-reconciliation-2026-12-21.v1.json).']
        other_rows = [r for r in document.get('supplemental_git_checkouts', []) if not text_root(r)]
        if other_rows:
            lines += ['', '## Other supplemental Git and Wiki checkout declarations', '',
                      'Descriptive local checkout metadata only; a Wiki clone is not an independent repository owner. No remote or local revision is inferred from a path.', '',
                      '| Identity | Reported local root | Evidence status |',
                      '|---|---|---|']
            for row in sorted(other_rows, key=lambda x: x['github_repo'].casefold()):
                lines.append(f'| `{row["github_repo"]}` | `{row["local_root"]}` | `{row["status"]}` |')
        text_rows = [r for r in document.get('supplemental_git_checkouts', []) if text_root(r)]
        dossiers = document.get('text_based_local_sources', [])
        if text_rows or dossiers:
            lines += ['', '## Text-based Git — documentary portfolio', '',
                      'Supplemental checkout observations only. Wiki checkouts are associated with their parent repository, not separate code owners. Local dossiers have no verified remote. None of these declarations grants code capture or publication authority.', '',
                      '| Identity | Local documentary root | Evidence status |',
                      '|---|---|---|']
            for row in sorted(text_rows, key=lambda x: x['github_repo'].casefold()):
                lines.append(f'| `{row["github_repo"]}` | `{row["local_root"]}` | `{row["status"]}` |')
            for row in sorted(dossiers, key=lambda x: x['id'].casefold()):
                lines.append(f'| `{row["id"]}` | `{row["local_root"]}` | `{row["status"]}` |')
    lines += [
        '', '## Interpretation and authority', '',
        '- `source_root_observed_in_smartdump_remote_unverified`: local path recorded by a snapshot, not proof of current GitHub origin or permissions.',
        '- `local_git_marker_seen`: a Git marker was previously reported, not proof of current remote or revision.',
        '- `github_verified_local_origin_unverified`: GitHub identity checked separately from the reported checkout path.',
        '- `user_declared_identity_snapshot_observed`: owner-declared repository identity and supplied source snapshot; remote, HEAD and visibility not verified.',
        '- `github_verified_operator_reported_local_origin`: public repository verified separately; exact local origin reported by operator, not independently rechecked.',
        '- `github_and_local_remote_verified`: historical investigation label; re-verify before any Git operation.',
        '- `operator_reported_paths_github_candidate_unverified`: operator-reported paths and GitHub existence; candidate identity only, no verified origin, revision or visibility, no selection/capture/Git authority.',
        '- `OBSERVED_SNAPSHOT` is **separate from** the declared verification status; it records only supplied offline ZIP evidence.',
        '- Only the canonical 55-role register defines C0 architectural scope; additional identities do not. Product implementations, contracts and releases belong to their owners.',
        '- No push, publication, privilege, runtime activation or public-content release follows from this inventory.', '',
        'For roles and functional boundaries, start with the [target portfolio](../target/PORTFOLIO.md) and [architecture](../target/architecture.md).', '',
    ]
    return '\n'.join(lines)


def main() -> int:
    parser = argparse.ArgumentParser()
    parser.add_argument('--check', action='store_true')
    args = parser.parse_args()
    content = render()
    if args.check:
        if not OUTPUT.is_file() or OUTPUT.read_text(encoding='utf-8') != content:
            print('ERROR: repository inventory markdown is stale')
            return 1
        print('PASS: repository inventory rendering is synchronized')
        return 0
    OUTPUT.write_text(content, encoding='utf-8')
    print(f'WROTE {OUTPUT.relative_to(ROOT)}')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
