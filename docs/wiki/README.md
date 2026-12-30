# GitHub Wiki publication of the final-system specification

**Status:** OFFLINE_INTEGRATION_PREPARED. The wiki snapshot is an independent Git repository in GitHub, not a directory automatically published from this coordination repository. The supplied files and successful local tests do **not** establish that the remote wiki, any owner repositories, or production systems were updated.

## Normative documentation precedence

1. **Owner repositories** remain normative for product code, precise contracts, release policy and deployed behavior.
2. **`docs/target/`** in this central repository defines the intended federated final-system behavior. The 24 functional chains are `TARGET_DESIGN` specifications; they are not claims of qualification or deployment.
3. **`docs/status/current.md`**, source-specific receipts and owner test results describe observed implementation and qualification evidence.
4. **`docs/guide/`** is a task-oriented reader guide derived from existing C0/owner evidence, including adjacent projects. It does not supersede the target or owner contracts.
5. **GitHub Wiki** is a rendered reading interface derived from the above, not a second normative spec.

## Source-to-wiki mapping

`python scripts/render_target_wiki.py` creates flat pages from canonical repository Markdown (47 pages in the original baseline; later target additions and the reader guide are discovered separately):

- `docs/target/*.md` (8 pages) → `Final-*` pages, with `docs/target/README.md` → `Final-System.md`.
- `docs/target/functional-chains/README.md` → `Functional-Chains.md`.
- `docs/target/functional-chains/{00..11}*.md` (12 pages) → `Functional-*.md`.
- `docs/target/functional-chains/chains/FC-*.md` (24 pages) → `FC-*.md`.
- `docs/target/daat/**/*.md` → `Daat-*` (relative path components joined with hyphens; duplicate slugs are rejected).
- `docs/guide/README.md` → `Ecosystem-Guide.md`; other guide files → `Guide-*` pages. `portfolio.md` is generated from the existing registers by `scripts/render_ecosystem_guide.py`.
- [AI operations manual](../ai/OPERATIONS.md) → `AI-Operations-Manual.md`.
- `docs/status/current.md` → `Implementation-Status.md`.
- `docs/inventory/README.md` → `Repository-Inventory.md`.

The export retains the Markdown content, rewrites local links to wiki page slugs, and replaces links to non-mirrored source files/JSON with repository code links. Each generated page includes the canonical source path and a SHA-256 of its source. The site navigation (`Home.md`, `_Sidebar.md`, `_Footer.md`) is maintained separately. The handwritten `Ecosystem-Tooling.md` page is retained as scoped earlier tooling reference; the reader guide covers all three engineering companions; its canonical references live in `docs/inventory/ECOSYSTEM_TOOLING.md` and `companion-tools.v1.json`. Do not edit `Repository-Inventory.md` directly: regenerate it from `docs/inventory/README.md` with the same renderer as the other generated pages. Older wiki pages and version-specific contracts remain available without being presented as current final-system proof.

## Repeatable offline update

Run the following PowerShell commands from the C0 repository root. The separate My Code checkout uses underscores in its directory name. If your clone is elsewhere, set `$C0Wiki` to that C0 Wiki checkout.

```powershell
$C0Wiki = '../kOA_Digital_Ecosystem.wiki'
if (-not (Test-Path -LiteralPath (Join-Path $C0Wiki '.git')) -or
    -not (Test-Path -LiteralPath (Join-Path $C0Wiki 'Home.md'))) {
    throw "C0 Wiki checkout not found at $C0Wiki"
}

python -X utf8 -B scripts/render_ecosystem_guide.py --check
python -X utf8 -B scripts/render_target_wiki.py --validate
python -X utf8 -B scripts/render_target_wiki.py --write --output-dir $C0Wiki --source-ref main
python -X utf8 -B scripts/render_target_wiki.py --check --output-dir $C0Wiki --source-ref main
python -X utf8 -B scripts/validate_c0_coordination.py
python -X utf8 -B scripts/validate_target_architecture.py
python -X utf8 -B -m unittest discover -s tests -v
```

Use `--check` without `--write` for a read-only comparison with the existing checkout. The C0 CI check `--validate` validates canonical sources and generated links. Wiki synchronization requires the separate `--check` against the checkout.

**Before publishing**, replace `main` with the verified default/source branch when different; the supplied ZIP archive does not establish the current remote branch. Review the generated diffs, exact contract ownership, security/privacy implications and release policy. Only commit/push the central repository and the wiki after that review. **Never run the exporter against a product owner's repository.**

The `--write` mode updates the generated target, guide, inventory and status mirror pages only and does not remove, rename or alter historical/manual wiki pages. `--check` flags missing, stale and orphaned generated wiki pages, so a renamed generated page can be retired deliberately after a review. No remote Git command is performed by the script.

## Acceptance checklist

- Every target document, all 24 FC specifications and all guide pages have one mirrored Wiki page.
- Every internal target-doc link resolves to a mirror page; non-mirrored resources link back to the source repository.
- `Home`, `_Sidebar`, `_Footer` start with task-oriented orientation and the final-system architecture and preserve access to earlier scoped evidence.
- Skope/EncyK acquisition, Médiathèque custody and EncyKlopedia read-consumption are not conflated.
- Every target chain retains `TARGET_DESIGN` scope; snapshots alone are not represented as deployments.
- All central C0/target tests and mirror checks pass.

## OrKestra owner Wiki (2026-12-28)

[OrKestra product documentation](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md) has its own associated Wiki checkout and prepared English pages. It is separate from this C0 target Wiki. Do not run the C0 renderer against that owner checkout. The reported local path, current revision and remote publication are distinct; see the inventory and follow-up ledger. The update of C0 documentation does not modify the OrKestra Wiki or publish either Wiki.
