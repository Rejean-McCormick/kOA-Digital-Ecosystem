# Kosmark — Konnaxion Universe and World workspace

**C0 coordination note · 25 December 2026 · OBSERVED_SNAPSHOT / DOCUMENTED.** Kosmark 5.0.0 is the active name of the formerly registered Konnaxion-Universe-Worlds-Manager. This note describes the supplied owner source and does not redefine its contracts or grant release or runtime authority.

## Identity and discovery

| Item | Current declaration |
|---|---|
| Product / local-only identity | Kosmark · `LocalSnapshot/Kosmark` |
| Owner-declared Windows root | `C:\mycode\Konnaxion\Kosmark` |
| Entry point | `Kosmark.pyw` → `kosmark.py` |
| Current owner documentation | `README.md`, `README_KOSMARK_V5.md`, `docs/STANDARD_OVERVIEW.md`, `docs/KX_UNIVERSE_PACK_V1.md` |
| Former name / path | `Konnaxion-Universe-Worlds-Manager` · `C:\mycode\Konnaxion\Konnaxion-Universe-Worlds-Manager` (historical/compatibility only) |
| GitHub, origin, HEAD, Wiki | Unknown / unverified; no URL inferred |
| C0 perimeter | Existing additional local-only read-only capture slot, outside the 55-role canonical target |

The supplied archive contains 41 project files plus its export index. Its [dated evidence ledger](../../../inventory/kosmark-observation-2026-12-25.v1.json) records the archive and per-file SHA-256 values. The [additional inventory](../../../inventory/additional-repositories.v1.json) and [documentary lifecycle policy](../../../inventory/documentary-sources.v1.json) select only the current root and resolve the old name to Kosmark. The 17 December scan and OrKestra frozen capability evidence retain their original identities and paths.

## Product role and authority

Kosmark is a local-first desktop workbench for the Konnaxion catalogue, not a runtime, data authority, deployment orchestrator or public publisher.

| Owner / surface | Responsibility and handoff |
|---|---|
| Kosmark | Inspect and reconcile the catalogues; preview packs; compose or revise Universe manifests and export reviewed ZIPs. Owns local UI preferences, drafts and comparison observations. |
| Konnaxion Worlds | Authoritative catalogue YAML, exact pack bindings and native validation/load engine. Kosmark delegates explicit local DEV changes to the installed engine. |
| Konnaxion | Owns operational Universe/World/Persona/WorldRelease state and authorization. Existing release identities and private scope remain owner-controlled. |
| Capsule Manager / Capsule Agent and PEP | Own release/deployment, routing, backups and authorized host operations. Kosmark may open the local Manager or inspect bounded non-sensitive metadata; no publishing from Kosmark. |
| KonnaxionDiag | Independent qualification and evidence; catalogue reconciliation is not qualification. |
| Wormhole | Navigation/alias proposals and local job links; no transfers of access or native authority. |
| C0 / Doc Server | Discover the registered source and documents, preserve provenance and respect separate qualification, publication and selection boundaries. |

## Observed workflow

1. **Local catalogue:** scan YAML at launch; no database or HTTPS access by default. A ZIP staged as incoming is not a canonical catalogue entry or a database load.
2. **Workshop:** inspect World bindings, relations and subscriptions; draft a private composition from existing valid World folders or revise a manifest with unchanged World/seed bindings. Validate through the real installed loader, back up and confirm before writing an existing manifest. Export the reviewed manifest and referenced Worlds only.
3. **Explicit local DEV load:** preview, validate and copy without overwriting divergent existing content. Require a measured loopback target and human non-tunnel confirmation; use the native `worlds_apply_universe` operation. No automatic load, remote mutation or Runtime Pack activation.
4. **Configured DB inventory:** on request, measure the target and read in a PostgreSQL READ ONLY transaction. Compare keys, versions, visibility, seed digests and release state; do not compare DB-local release IDs across databases.
5. **Public HTTPS inventory:** on request, perform anonymous TLS-verified GET observations without cross-origin redirects; compare active public entries and routes. "Not listed" does not prove absence of private data; unread sources are unknown. No authentication or visual qualification implied.
6. **Integrations and local diagnostic:** open owner tooling and bounded read-only observations; use KonnaxionDiag for qualification and Capsule Manager/PEP for any separately authorized release. No credentials in UI preferences or raw secret output in the session journal.

## Documented native contracts

The owner documentation identifies `kx-universe-pack/v1` as composition, `kx-world-pack/v1` as exact WorldRelease bindings, `ethikos-demo-scenario/v3` as host scenario and `kx-world-personas/v1` as persona projection metadata. Its V5 guide documents World Engine **0.3.7** with digest `dbce6b9325f55cdec9f1f8dd4dadfd272e89b7fb1dd47fed4af37caa658dc746`. These are owner-documented references, not independently verified installed contracts or new IK profiles. World promotion and external Kristal Runtime Pack activation remain distinct; in identity-binding-only projections Kristal retains its epistemic authority.

For owner source review, use `tools/studio_catalog.py`, `tools/studio_workspace.py`, `tools/kx_universe_loader.py`, `tools/studio_runtime.py`, `tools/public_inventory.py`, `tools/doctor.py`, and the owner tests. No copy of those implementations is added to C0.

## Acceptance gates

- **Identity / discovery:** compare the installed root with the declaration; refresh Doc Server from the C0 registers and verify a single selectable Kosmark entry. The 100 declared historical/current code roots (98 selectable) and 55 canonical roles are unchanged.
- **Runtime:** verify the exact host interpreter, installed engine revision/digest, local loopback and absence of a remote tunnel before any explicitly authorized load. No tests against a real DB, public HTTPS or Windows installation are claimed here.
- **Independent qualification / publication:** exact-input evidence and separate owner-native permissions are still required. OrKestra's old capability reference is historical and blocked, not automatically rebound. The FR/EN navigation is documented; ecosystem multilingual qualification remains unverified.

See [component summary](../../../1-Overview/Components-Konnaxion-and-Malkuth.md), [governed-work guide](../../../guide/work-and-governance.md), [documented owner authority map](../../10-system/authority-map.md) and [C0 contract map](../contract-map.md).
