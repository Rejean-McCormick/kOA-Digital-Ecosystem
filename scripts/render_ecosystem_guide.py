#!/usr/bin/env python3
"""Render the reader-facing repository navigator from existing C0 registers."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUT = Path("docs/guide/portfolio.md")


def load(root: Path, path: str):
    return json.loads((root / path).read_text(encoding="utf-8"))


def cell(value: str) -> str:
    return value.replace("|", r"\|").replace("\n", " ")


def render_local_capture(rows: list[dict]) -> list[str]:
    """Project selected local identities and their optional declared role without paths."""
    lines = ["", "## Local-only code capture identities", "",
             "These are disclosed identifiers from the existing C0 registry, not new GitHub URLs, public product releases or canonical roles. "
             "Exact local paths and capture status remain in the [declared inventory](../inventory/repositories.md).", "",
             "| Local snapshot identity | Scope |",
             "|---|---|"]
    for r in sorted(rows, key=lambda x: x["id"].casefold()):
        scope = "Explicit read-only local code capture; no GitHub identity"
        if r.get("role"):
            scope += ". " + cell(r["role"])
        lines.append(f"| `{cell(r['id'])}` | {scope} |")
    return lines


def render_unselected_local(rows: list[dict]) -> list[str]:
    """Describe supplied local snapshots without adding to selected-code counts."""
    if not rows:
        return []
    lines = ["", "## Unselected local snapshot observations", "",
             "Historical offline observations and dated documentary follow-ups; no new code-capture root, independently verified GitHub identity or admission.", "",
             "| Local snapshot identity | Declared role |", "|---|---|"]
    seen = set()
    for r in sorted(rows, key=lambda x: x["id"].casefold()):
        ident = r["id"].casefold()
        if ident in seen or r.get("github_repo") is not None or r.get("github_url") is not None or any(r.get(k) is not False for k in ("code_capture_authority", "git_operation_authority", "publication_authority", "qualification_authority")):
            raise ValueError("Invalid unselected local snapshot observation")
        seen.add(ident)
        lines.append(f"| {chr(96)}{cell(r['id'])}{chr(96)} | {cell(r['role'])} |")
        follow = r.get('documentary_checkout_follow_up')
        if follow:
            if any(follow.get(k) is not False for k in ('code_capture_authority', 'git_operation_authority', 'publication_authority', 'qualification_authority')):
                raise ValueError('Unsafe documentary follow-up')
            wiki = follow['wiki']
            if wiki.get('status') != 'USER_REPORTED_PATH_REMOTE_UNVERIFIED':
                raise ValueError('Unexpected wiki observation status')
            lines.append(f"| ↳ Same identity, documentary follow-up | [Owner source]({follow['github_url']}) (historical operator report) · [Owner Wiki]({wiki['github_url']}) (reported; current remote unverified); no additional code root |")
    return lines


def render(root: Path = ROOT) -> str:
    canonical = load(root, "docs/inventory/repositories.json")
    target = load(root, "docs/target/portfolio.v1.json")["repositories"]
    extra = load(root, "docs/inventory/additional-repositories.v1.json")
    additional = extra["repositories"]
    local = extra["local_snapshot_repositories"]
    companions = load(root, "docs/inventory/companion-tools.v1.json")["repositories"]
    by = {r["github_repo"]: r for r in canonical}
    if set(by) != {r["repository"] for r in target} or len(by) != len(canonical):
        raise ValueError("Canonical inventory/target portfolio mismatch")
    all_ids = [r["github_repo"].casefold() for r in canonical + additional + companions]
    remote_only = extra.get("remote_identity_observations", [])
    all_ids += [r["github_repo"].casefold() for r in remote_only]
    all_ids += [r["id"].casefold() for r in local]
    unselected = extra.get("unselected_local_snapshot_observations", [])
    all_ids += [r["id"].casefold() for r in unselected]
    if len(all_ids) != len(set(all_ids)):
        raise ValueError("Duplicate discovery identity")
    for r in local:
        if r.get("github_repo") is not None or r.get("github_url") is not None or r.get("code_capture_authority") is not True:
            raise ValueError("Local-only identity is not an authorized local capture")
    def label(r):
        ident = r["github_repo"]
        url = r.get("github_url")
        # Do not advertise unverified remote availability as a confirmed link.
        return f"[{ident}]({url})" if url and r.get("scope") != "UNKNOWN" else f"`{ident}` (declared; remote unverified)"
    policy = load(root, 'docs/inventory/documentary-sources.v1.json')
    retired = {r['catalog_identity'].casefold() for r in policy['observations'] if r['status'] == 'archived'}
    excluded_count = sum(r['github_repo'].casefold() in retired or r.get('selectable') is False
                         for r in canonical + additional + companions)
    excluded_count += sum(r.get('selectable') is False for r in local)
    n = len(canonical) + len(additional) + len(companions) + len(local)
    lines = [
        "# Repository navigator — the declared ecosystem",
        "",
        "<!-- Generated by scripts/render_ecosystem_guide.py from existing C0 registers. -->",
        "",
        "This is a reader-oriented projection of the existing inventory and target portfolio. "
        "It does not create a new register, admit a project to the architecture, certify a Git identity or authorize a Git operation. "
        "Local filesystem paths, raw snapshots, restricted host routing, credentials and deployment claims are intentionally omitted.",
        "",
        f"**{len(canonical)} canonical target roles · {len(additional)} additional Git identities · "
        f"{len(companions)} engineering companions · {len(local)} explicit local-only code roots = {n} declared historical/current roots; {n - excluded_count} selectable roots.**",
        "",
        "Use the [guide](README.md) for task-based routes, [canonical portfolio](../target/PORTFOLIO.md) for formal role coverage, "
        "[inventory](../inventory/README.md) for declared paths/status, and [evidence](current-landscape.md) for dated observations.",
        "",
        "## Canonical target roles",
        "",
        "The roles below are design descriptions from the canonical portfolio, not evidence of deployed functionality.",
        "",
        "| Repository | Target family | Target role |",
        "|---|---|---|",
    ]
    for r in sorted(target, key=lambda x: (x["family"], x["repository"].casefold())):
        if r["repository"].casefold() in retired:
            continue
        lines.append(f"| {label(by[r['repository']])} | {cell(r['family'].replace('_', ' '))} | {cell(r['target_role'])} |")
    lines.extend(["", "## Additional owner and selected reference identities", "",
                  "These rows are outside the 55-role architecture baseline. An external namespace is not a kOA owner; a declared remote is not a new qualified integration.", "",
                  "| Repository | Declared role or relationship |",
                  "|---|---|"])
    for r in sorted(additional, key=lambda x: (x["github_repo"].casefold())):
        if r["github_repo"].casefold() in retired:
            continue
        role = r.get('role', 'Declared additional identity')
        if r.get('selectable') is False:
            role += ' Not enrolled for code capture.'
        lines.append(f"| {label(r)} | {cell(role)} |")
    lines.extend(["", "Retired medical identities are excluded from current selections; see [Klinik transition](../inventory/KLINIK_TRANSITION.md) for historical evidence."])
    lines.extend(["", "## Engineering companion tools", "",
                  "| Repository | Declared role |",
                  "|---|---|"])
    for r in sorted(companions, key=lambda x: x["github_repo"].casefold()):
        lines.append(f"| {label(r)} | {cell(r['role'])} |")
    lines.extend(render_local_capture(local))
    lines.extend(render_unselected_local(unselected))
    if remote_only:
        evidence = load(root, "docs/inventory/github-owner-reconciliation-2026-12-21.v1.json")
        counts = evidence["counts"]
        lines.extend(["", "## GitHub identity reconciliation — outside the selected code scope", "",
                      f"The dated observation covers **{counts['observed_owner_repositories']} public owner repositories**, "
                      f"including {counts['archived']} archived repositories. The former kOA-Digital-Ecosystem-GitHub-Audit identity now corresponds to kOA-Audit; kOA-Graph is a subsequent separate registration; "
                      f"{counts['new_remote_identity_observations']} were added as remote identity observations, not selected code roots. "
                      "A repository's archive flag does not establish its implementation maturity.", "",
                      "| Repository | Relationship | GitHub state |", "|---|---|---|"])
        for r in sorted(remote_only, key=lambda x: x["github_repo"].casefold()):
            state = "Archived" if r["github_archived"] else "Not archived"
            lines.append(f"| {label(r)} | {cell(r['role'])} | {state} |")
        # Reflect verified supplemental public owner identities without disclosing local paths.
        supplemental = {r["github_repo"].casefold(): r for r in extra.get("supplemental_git_checkouts", [])}
        rows = [r for r in evidence["remote_observations"] if r["inventory_section"] == "supplemental_git_checkouts"]
        lines.extend(["", "### Supplemental public identities", "",
                      "These are independently declared documentary checkout identities, not extra architecture roles or selected code roots.", "",
                      "| Repository | GitHub state |", "|---|---|"])
        for r in sorted(rows, key=lambda x: x["github_repo"].casefold()):
            identity = r["github_repo"]
            if identity.casefold() not in supplemental:
                raise ValueError("Observed supplemental identity absent from inventory: " + identity)
            state = "Archived" if r["archived"] else "Not archived"
            lines.append(f"| [{identity}](https://github.com/{identity}) | {state} |")
        lines.extend(["", "See the [dated remote observation](../inventory/github-owner-reconciliation-2026-12-21.v1.json) "
                      "for unconfirmed non-Wiki identities, coverage and limits."])
    lines.extend(["", "Associated Wiki roots and extra documentary-only sources are not additional code identities. "
                  "See [declared inventory and verification rules](../inventory/README.md).", ""])
    return "\n".join(lines)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    path = ROOT / OUTPUT
    content = render()
    if args.check:
        if not path.is_file() or path.read_text(encoding="utf-8") != content:
            print("ERROR: repository navigator is stale")
            return 1
        print("PASS: reader repository navigator matches existing inventory and target portfolio")
    else:
        path.write_text(content, encoding="utf-8")
        print("WROTE", OUTPUT)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
