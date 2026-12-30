# kOA repository inventory

For **all repository roles in the final-system design**, see the [target portfolio](../target/PORTFOLIO.md) and [target architecture](../target/architecture.md). This inventory remains an identity and declared-path registry, not evidence of integration.

A [reader-facing repository navigator](../guide/portfolio.md) derives its roles and identities from these registers without duplicating local paths or creating another registry. The [21 December landscape](../guide/current-landscape.md) compares the declared inventory against the supplied documentary export.

This directory documents **the currently declared kOA repository perimeter**, keeping repository identities separate from archived surveys, third-party clones, and personal research projects.

- [`GRAPH_FOCUS.md`](GRAPH_FOCUS.md) — guide to focused graph views.
- [`graph-focus.v1.json`](graph-focus.v1.json) — typed focused paths, branches, contracts, documentary evidence, and maturity levels (separate from application qualification).
- [`repositories.json`](repositories.json) — **Canonical machine-readable inventory**, 55 registered repositories.
- [`github-owner-reconciliation-2026-12-21.v1.json`](github-owner-reconciliation-2026-12-21.v1.json) — dated, read-only observation of 115 public owner repository identities; not a separate authority or code selection.
- [`additional-repositories.v1.json`](additional-repositories.v1.json) — additional registered owner repositories, selected external references and associated documentation checkouts; shown separately in [`repositories.md`](repositories.md), outside the current 55-role architecture baseline.
- [**Key ecosystem repositories and tooling**](ECOSYSTEM_TOOLING.md) and [`companion-tools.v1.json`](companion-tools.v1.json) — verified GitHub links for **[kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server)**, **[kOADiag](https://github.com/Rejean-McCormick/kOADiag)** and **[GitHub Audit](https://github.com/Rejean-McCormick/kOA-Audit)**, declared local checkouts, and their hinge roles. These companion tools do not change the 55-entry canonical inventory.
- [**GitHub Audit operations and evidence**](GITHUB_AUDIT.md) — [public dashboard](https://rejean-mccormick.github.io/kOA-Graph/index.html#validations), local scan and weekly GitHub observation.
- [`code-snapshots-53.v1.json`](code-snapshots-53.v1.json) — SHA-256 ledger for 53 offline code archives, with audit status `NOT_EVALUATED`.
- [`code-snapshots-55-2026-11-23.v1.json`](code-snapshots-55-2026-11-23.v1.json) — separately dated SHA-256 ledger for 55 supplied offline code snapshots from 23 November 2026; this does **not** supersede the historical 53-snapshot ledger or prove code/documentation conformity.
- [23 November documentation/code issue compilation](../audit/2026-11-23-documentation-drift.md) — triaged owner issues; diK deferred during its owner update.
- [`repositories.md`](repositories.md) — human-readable generated view of the same declared perimeter.
- [`owner-source-observations-2026-11-24.v1.json`](owner-source-observations-2026-11-24.v1.json) — dated **offline observation** of the EncyKlopedia and C0 source ZIPs (SHA-256, source boundaries and caveats). The 55 identities and all historical Git verification statuses remain unchanged.
- [diK/Kristalizer integration coordination](../2-Technical-Reference/40-integration/dik-kristalizer/README.md) — source-root evidence and the separate owner-boundary workstream.
- [`GITHUB_DESCRIPTIONS.md`](GITHUB_DESCRIPTIONS.md) — proposed GitHub descriptions for related applications.
- [`apps-skope-ekole.json`](apps-skope-ekole.json) — Skope / Ékole application metadata.

The [Ekole ownership map](../1-Overview/Components-Skope-and-Ekole.md#ekole) links Ekole Core to its two independent content repositories. The November 12 registration records a user-reported local Git marker for Ekole-Quebec. Its GitHub identity was checked separately.

[Iconik](https://github.com/Rejean-McCormick/Iconik) is the independent visual asset studio. Its local checkout and recorded identity status are maintained in the canonical inventory. See the [Iconik integration reference](../2-Technical-Reference/40-integration/iconik/index.md) for asset ownership, interfaces and qualification limits.

**[LattiK](https://github.com/Rejean-McCormick/LattiK) (30 November 2026):** registered as an additional owner repository with its [Wiki](https://github.com/Rejean-McCormick/LattiK/wiki). GitHub identity checked; local Git origin, revision and Wiki remote remain unverified. See [LattiK coordination](../2-Technical-Reference/40-integration/lattik/README.md). The 55-role baseline and historical evidence remain unchanged.

## Inclusion rules

An entry belongs to the canonical register if it is within the declared kOA owner portfolio, has a declared GitHub identity and local path, and has not been explicitly excluded or retired. Out-of-scope research, third-party or wiki clones, missing paths, and historical captures do not automatically qualify. Documentation and diagnostic companion tools are listed separately.

Each row reflects **the quality of the latest recorded observation**; it does not certify that local disk contents, Git `origin`, or HEAD are unchanged today. An unverified local remote must be identified as unverified.

The optional `latest_snapshot_observation` field in `repositories.json` refers to **additional offline source evidence only**, not an upgrade of the `status` field. In particular, EncyKlopedia is already registered; the 24 November archive does not justify a duplicate entry or a change of GitHub identity. Its owner documentation separately identifies the V32.2 source, V8 documentation and an independently distributed V8 station, and warns of a historical GitHub naming collision.

## Additional repositories for CI triage

These repositories are tracked here for CI follow-up outside the C0 owner portfolio. The Windows paths are user-reported. Local Git origins and revisions remain unverified.

| Repository | Reported local checkout root | Reported local wiki page | Source available for triage |
|---|---|---|---|
| [King-Klown-Canon](https://github.com/Rejean-McCormick/King-Klown-Canon) | `C:\mycode\01-Text_Based_Git\King_Klown\king-klown-canon` (reported `.git` marker) | `C:\mycode\01-Text_Based_Git\King_Klown\king-klown-canon.wiki\Home.md` | User-reported checkout |
| [kOA-Digital-Ecosystem-GitHub-Audit](https://github.com/Rejean-McCormick/kOA-Audit) | `C:\mycode\kOA_Digital_Ecosystem\kOA-Audit\kOA-Audit` (operator-reported working root) | `C:\mycode\kOA_Digital_Ecosystem\kOA-Audit\kOA-Audit.wiki\Home.md` | Source snapshot supplied 2026-11-24; [operating evidence, 2026-11-28](GITHUB_AUDIT.md) |
| [VotingMachine](https://github.com/Rejean-McCormick/VotingMachine) | Unknown | Unknown | Source snapshot supplied 2026-11-24 |

## Git synchronization safety

This inventory is **descriptive, not an instruction to publish**. A `scope=PUBLIC` entry is neither GitSink permission nor evidence that a repository is ready for pushing. Explicit selection, verification of the Git root and `origin`, and publication gates are required before any Git write.

For integration evidence, see [current status](../status/current.md) and the [authority map](../2-Technical-Reference/10-system/authority-map.md).

## Language work contexts (2026-11-26)

The [multilingual documentary view](../2-Technical-Reference/40-integration/multilingual/README.md) groups 12 components for work and export without changing the 55-entry canonical registry or target roles.

## Local documentary sources (2026-11-26)

See [`documentary-sources.v1.json`](documentary-sources.v1.json) for the six historical catalogue entries that were unresolved in the last Doc Server export. GF Audit is a local archive, Konnaxion's two diagnostic views are consolidated under the current owner, Kristal-Reference is archived (2026-10-03), LevelUpDiag-Kristal is a historical predecessor functionally consolidated into KristalDiag (not Navigation), and UCKK is a functional domain whose three declared components replace the generic source. Doc Server reads this lifecycle policy at startup, falling back to its bundled copy. This register is descriptive, not a Git inventory or a permission to publish. The 55 canonical paths remain unchanged. Doc Server's actual installed root is recorded in [`companion-tools.v1.json`](companion-tools.v1.json).


## UCKK local checkout confirmation (2026-11-30)

The operator supplied Git marker paths for two UCKK component checkouts. The checkout root excludes `.git`.

| Documentary target | Reported Windows checkout root | Evidence |
|---|---|---|
| `LocalSnapshot/uckk-moodle` | `C:\mycode\UCKK\uckk-moodle` | User-reported `.git` marker; remote identity and revision unverified |
| `Rejean-McCormick/UCKK-Assets` | `C:\mycode\UCKK\UCKK_Assets` | User-reported `.git` marker; existing canonical identity and path unchanged |

The machine-readable paths are recorded in [`documentary-sources.v1.json`](documentary-sources.v1.json) under the UCKK domain's `documentary_target_observations`. `C:\mycode\UCKK` remains the workspace parent, not a repository root. The existing UCKK-Ops-Console entry and the 55-entry canonical baseline are unchanged. This is local documentary discovery evidence, not a Git origin check, release, or integration qualification.

## Katalyse — 2026-11-30 coordination supplement

Katalyse is recorded in the additional repository registry; 55-role target baseline unchanged. [C0 return loop](../2-Technical-Reference/40-integration/katalyse/README.md).

## Kristal diagnostic identities (2026-12-01)

The [diagnostic lifecycle and authority note](KRISTAL_DIAGNOSTICS.md) corrects the former documentary alias. The six historical catalogue observations are retained; `LocalSnapshot/LevelUpDiag-Kristal-Navigation` is now a separate active local documentary source. KristalDiag remains an existing canonical owner, not an additional entry. No Git identity, origin, revision, qualification, or publication authorization is inferred for Navigation. Doc Server must consume the updated registry; its installed catalogue/cache and bundled fallback were not updated by C0.

## Klinik — active medical-domain owner (2026-12-02)

[Klinik](https://github.com/Rejean-McCormick/Klinik) and its [wiki](https://github.com/Rejean-McCormick/Klinik/wiki) replace the former medical application in the 55-entry canonical register. See the [transition and authority note](KLINIK_TRANSITION.md). Historical ledgers and the separate legacy engineering verifier retain their original identities.

## kOA UI Design Definition — 2026-12-05

[kOA-UI_Design-Definition](https://github.com/Rejean-McCormick/kOA-UI_Design-Definition) is registered as an additional owner repository for the shared UI design language, centralized appearance and technology registries, and cross-framework integration guidance. Its public GitHub identity was confirmed on 2026-12-05. The reported repository root is `C:\mycode\kOA_Digital_Ecosystem\kOA-UI_Design-Definition`; the reported [Wiki](https://github.com/Rejean-McCormick/kOA-UI_Design-Definition/wiki) root is `C:\mycode\kOA_Digital_Ecosystem\kOA-UI_Design-Definition.wiki`. Local Git origins, revisions and the Wiki remote remain unverified. The 55-role canonical baseline, historical evidence and GitSink enrollment remain unchanged. Registration does not establish application conformance, architectural admission or publication authorization.

## Khorus — 2026-12-06 identity and local paths

[Khorus](https://github.com/Rejean-McCormick/Khorus) is registered as an additional owner repository for independent local-first singing practice and vocal pitch analysis. Its public GitHub identity was confirmed on 2026-12-06. The owner reports the Git marker `C:\mycode\Ekole\Khorus\Khorus\.git` and [Wiki](https://github.com/Rejean-McCormick/Khorus/wiki) home `C:\mycode\Ekole\Khorus\Khorus.wiki\Home.md`. The local roots, Git origins, revisions and Wiki remote have not been independently verified. Registration does not imply integration with Ekole, GitSink enrollment, architectural admission or runtime qualification; the canonical 55-role baseline and historical evidence remain unchanged.

See the [Kamel and Inkuisite coordination supplement](../2-Technical-Reference/40-integration/kamel-inkuisite/README.md) for roles, evidence limits and admission gates. The owner reports Git markers `C:\mycode\Kamel\Kamel\.git` and `C:\mycode\Ekole\Inkuisite\.git`; their parent directories are the registered local roots for source capture. Local origins and revisions remain unverified, as does the Inkuisite wiki checkout path.

## Additional application source observations — 2026-12-16

[Kor, Khorus and Inkuisite](../2-Technical-Reference/40-integration/kor-khorus-inkuisite/README.md) have dated [offline source observations](owner-source-observations-2026-12-16.v1.json). Kor is now registered as [Rejean-McCormick/Kor](https://github.com/Rejean-McCormick/Kor), public identity verified on 2026-12-16; the operator supplied its local Git marker, but local origin and HEAD remain unverified. Its previous offline alias was `LocalSnapshot/kor`. KorDiag 1.3.0 is registered separately as [Rejean-McCormick/KorDiag](https://github.com/Rejean-McCormick/KorDiag): public repository identity verified 2026-12-16 after operator creation, snapshot root observed, local origin and HEAD unverified. Khorus and Inkuisite maintain their previously recorded GitHub identities and verification statuses. No canonical 55-role expansion, GitSink enrollment or remote operation follows.

## Doc Server local catalogue audit — 2026-12-16

The operator audit confirmed all 94 documentary roots, all 67 previously declared code roots and all 67 direct origin matches. 9 additional Git identities are now recorded for local capture only; the 55-role target baseline is unchanged. Three configured GitHub origins returned 404 (not found or inaccessible); their identity remains local-origin evidence, with no confirmed remote URL. The former UCKK-Moodle origin resolves to the current UCKK repository; only `C:\mycode\UCKK\uckk-moodle` is its checkout root, not the workspace parent. The historical functional-domain observation is retained. The secondary mediatheque-references checkout shares the canonical Mediatheque-blank origin and remains a separate documentary source. No Git write, architectural admission, shared revision, publication permission or release qualification follows. See [audit observation](docserver-catalog-audit-2026-12-16.v1.json).
The four MA-Gustave repositories are external public reference checkouts explicitly selected for local capture, not kOA owner repositories.

## Remote identity reconciliation — 2026-12-16 (after the local audit)

The operator confirms that Ekole-Atelier-Images is retired and superseded by [Iconik](https://github.com/Rejean-McCormick/Iconik), already in the canonical inventory. The old local checkout is retained as historical evidence, not a separate active code or documentary identity; no path deletion or Git origin change follows. The GitHub metadata lookup now confirms [BoKristal](https://github.com/Rejean-McCormick/BoKristal) and [LevelUpDiag](https://github.com/Rejean-McCormick/LevelUpDiag) as public, with their previously audited local roots unchanged. The earlier 404 and 76-root audit observations remain historical.

Expected active scope: 55 canonical repositories, 17 additional repositories, 3 companion tools (75 code roots), and 93 distinct documentary entries, subject to a new local audit. See [remote reconciliation](docserver-remote-reconciliation-2026-12-16.v1.json). No target role, integration, release, publication or qualification decision is changed.

## KeyFlow source roots — 2026-12-16 (after remote identity reconciliation)

The owner supplied separate snapshots of [KeyFlow](https://github.com/Rejean-McCormick/KeyFlow) 0.1.0, [KeyFlow-Diag](https://github.com/Rejean-McCormick/KeyFlow-Diag) suite 0.1.0, and the KeyFlow wiki. Both repository identities are verified public on GitHub; exact local origins and HEAD remain to be verified. The previous `C:\mycode\KeyFlow` parent observation is historical and is superseded by the precise repository roots `C:\mycode\KeyFlow\KeyFlow` and `C:\mycode\KeyFlow\KeyFlow-Diag`. The wiki at `C:\mycode\KeyFlow\KeyFlow.wiki` belongs to KeyFlow; it is not an independent code identity. No owner source or diagnostic target configuration was changed. See [snapshot evidence and limitations](keyflow-source-observations-2026-12-16.v1.json).

Expected active scope: 55 canonical, 19 additional, 3 companions (77 code roots); 94 distinct documentary identities and 17 outside the code scope, subject to local audit. No architectural admission, publication or qualification follows.

## GitHub profile / ecosystem atlas — 2026-12-17

[Rejean-McCormick/Rejean-McCormick](https://github.com/Rejean-McCormick/Rejean-McCormick) is the public GitHub profile and navigation atlas of the wider initiative, not a C0 architecture owner. The operator reports a successful clone at `C:\mycode\Rejean-McCormick` and a verified local README update. Public repository identity and default branch were checked separately on 2026-12-17; the exact local HEAD, independent local origin check and publication of the revised README remain unverified. See [profile source observation](profile-source-observation-2026-12-17.v1.json).

Register this one checkout in the additional inventory for normal Doc Server source and documentary discovery. Do not create a duplicate local-only, wiki or companion identity. The 55 canonical repositories, 3 companions, prior documentary rules and historical evidence remain unchanged. No integration, GitSink enrollment or publication/qualification authorization follows.

**Expected current scope:** 55 canonical + 20 additional + 3 companions = 78 declared code roots; 95 documentary entries, 17 outside the code scope, subject to a fresh local Doc Server audit. The additional registered profile is independent of the public atlas's broader repository directory.


## Local code capture and restored Git checkouts — 2026-12-17

The operator explicitly requested read-only code capture for the projects with actual local source files. GF Audit and MediKristal are declared as additional Git checkouts with their independently observed public GitHub identities and operator-reported exact local origins. GF Audit reports remain a separate documentary source at the previous `gf-audit` root. MediKristal's sibling diagnostic repository retains its canonical identity, and the reported Wiki path is associated with MediKristal. KinCityV36 is consolidated under the existing Kin-City checkout; the historical folder is not deleted.

Twelve local-only identities with operator-observed source files are declared in `additional-repositories.v1.json` under `local_snapshot_repositories`, each with explicit `code_capture_authority: true`, a safe exact local root, and no GitHub identity or publication/qualification authority. Doc Server must use the live register; a SmartDump alias, directory discovery or bundled fallback does not authorize code. At that stage, secondary Mediatheque-blank documentation, GF Audit historical reports and the historical Univers-Cite-Catho entry were documentary-only. See [operator reconciliation](docserver-local-scope-reconciliation-2026-12-17.v1.json).

Expected scope: 55 canonical, 22 additional Git identities, 3 companions and 12 explicit local code roots (92 declared code roots); 95 distinct documentary catalogue entries, 3 outside the code scope, subject to installed audit. The 55-role architectural baseline and all prior dated observations remain unchanged.


## Univers-Cité Chrétienne — 2026-12-17

The official [public homepage](https://ucc.uckk.org), observed on 2026-12-17, identifies **Univers-Cité chrétienne** (C0 display name: Univers-Cité Chrétienne) as an independent relational encyclopaedia under construction. Thinkers and authors are the primary navigation; a derived glossary links their concepts, expressions, works and sources. Christian heritage, including a substantial Catholic corpus, is the initial scope, not the intellectual horizon. The stated ambition extends to other thinkers, works and traditions across human intellectual history. The site reports 11 learning paths and 110 seminar plans, declares AI selection and explicitly identifies the designer's two additions, Pierre Teilhard de Chardin and *Le Dieu cosmique*. No ecclesiastical recognition is inferred.

The operator subsequently relocated the source directory to `C:\mycode\KatholiK\Univers-Cite-Chretienne`, as recorded in the later snapshot index. All 291 project files are byte-identical to the earlier snapshot; only the snapshot index changed. The former path `C:\mycode\UCKK\Univers-Cite-Catho` remains historical provenance. Placement under the KatholiK directory does not define the UCC project name or doctrinal scope. The snapshot includes the Moodle module `local_uckk` (release `2.0.0-UCC`), PHP, JavaScript and tests. The code root is separately authorized as local-only until an exact GitHub identity and local origin are confirmed. Public homepage observation does not establish the deployed revision or a Git repository linkage.

## Separate Catholic project entries — 2026-12-17

[calendrier-catholique](https://github.com/Rejean-McCormick/calendrier-catholique) remains explicitly Catholic. Its public GitHub identity was verified with reported size zero; its local version 3.2.0 workspace snapshot is independent evidence. [Mediatheque-Catho](https://github.com/Rejean-McCormick/Mediatheque-Catho) is separately registered with its observed local source and associated Wiki snapshots. These entries do not define or limit the UCC identity. Neither local origin, exact HEAD, corpus redistribution nor publication is implied. See [snapshot, public site and identity reconciliation](docserver-ucc-chretienne-inventory-2026-12-17.v1.json).

Expected scope as of 2026-12-17: 55 canonical + 24 additional Git identities + 3 companions + 13 explicit local code roots = 95 code roots; 97 distinct catalogue entries, 2 documentary-only. The prior reconciliation remains dated historical evidence. Actual availability is subject to a fresh installed audit.

<!-- gitsink-registry-consumer-v870 -->
## GitSink local checkout declarations

GitSink Runner 8.7+ reads the local `repositories.json`, `additional-repositories.v1.json`
and `companion-tools.v1.json` (including explicit Wiki clone roots). The
`supplemental_git_checkouts` section in the existing additional registry records
repository checkout roots outside the 55-role architecture baseline and the Doc Server
code-capture catalogue, or fills a previously unknown Wiki root. It is descriptive
checkout evidence, not architecture admission, code-capture authority, or Git authorization.
Explicit primary declarations take precedence. Unknown, ambiguous, or out-of-root
paths block execution. A fresh exact Git root and origin check is required by the
Runner for each operation; its independent identity perimeter and confirmation remain mandatory.
The legacy Runner list is used only during the one-time migration, never at runtime.
<!-- /gitsink-registry-consumer-v870 -->

## Exact Git checkout reconciliation — 2026-12-18

The operator's diagnostic identified independent exact Git roots for
[Ekole-Kalendar](https://github.com/Rejean-McCormick/Ekole-Kalendar),
[Univers-Cite-Chretienne](https://github.com/Rejean-McCormick/Univers-Cite-Chretienne),
[MediKristal](https://github.com/Rejean-McCormick/MediKristal) and
[MediKristal-LevelUpDiag-](https://github.com/Rejean-McCormick/MediKristal-LevelUpDiag-).
The first two supersede formerly authorized local-only identities; Ekole-Kalendar
is also removed from the supplemental GitSink-only list to eliminate the duplicate.
The two MediKristal roots now resolve under the actual `-MediKristal` parent.
Associated Wiki clones remain documentary checkouts, not separate code projects.

See the [dated reconciliation record](docserver-git-root-reconciliation-2026-12-18.v1.json)
for the operator-reported exact roots, origins and markers; public GitHub identities
were checked separately. HEAD, deployed revision and qualification are unknown.
The older capture ledgers remain unchanged.

Declared scope on 2026-12-18 before the Klinik local-only additions: 55 canonical + 26 additional Git identities + 3 companions
+ 11 explicit local code roots = 95 code roots. Actual availability requires a
fresh installed audit. No GitSink execution or publication authorization follows.

## Klinik workspace — 2026-12-18

The 2026-12-18 reconciliation recorded the active application, four then-authorized local source roots, external Kristal and Konstellation dependencies and index-only data roots. The [transition note](KLINIK_TRANSITION.md) retains the canonical owner and wiki. The 55-owner baseline and dated previous inventory counts were unchanged; that reconciliation added four then-authorized local capture roots, subject to installed Git-boundary checks. The next section supersedes these four capture identities. No workspace parent or archive copy is a code root.


## Klinik and Pathos repository alignment — 2026-12-19

[Klinik](https://github.com/Rejean-McCormick/Klinik) remains the canonical medical application. [Pathos](https://github.com/Rejean-McCormick/Pathos) and [Klinik-Pathos-Diag](https://github.com/Rejean-McCormick/Klinik-Pathos-Diag) are verified additional GitHub identities. Their reported local roots and the two wiki checkouts are registered in the existing inventories. The four former local-only capture IDs have been superseded by the two new Git identities; the medical data and runtime are not Git repositories.

Declared scope on 2026-12-19: **55 canonical + 28 additional Git identities + 3 companions + 11 explicit local-only code roots = 97 code roots**. Availability, local origin and exact revision still require an installed audit. No target-role expansion, GitSink enrollment or publication of product code or data follows.

[Current Klinik group](klinik-local-scope.v1.json) · [Repository transition](KLINIK_TRANSITION.md) · [Dated evidence](klinik-repository-reconciliation-2026-12-19.v1.json).


## kOA Workflow and kOA Wormhole — 2026-12-21

Both public GitHub repository identities, their default branches and their independent Wiki home pages and displayed clone URLs were checked on 2026-12-21. The four Windows checkout roots come from the corresponding supplied SmartDump indices.

| Repository | Snapshot-derived local checkout root | Associated Wiki checkout root |
|---|---|---|
| [kOA-Workflow](https://github.com/Rejean-McCormick/kOA-Workflow) | `C:\mycode\kOA_Digital_Ecosystem\kOA-Workflow` | [Wiki](https://github.com/Rejean-McCormick/kOA-Workflow/wiki) · `C:\mycode\kOA_Digital_Ecosystem\kOA-Workflow.wiki` |
| [kOA-Wormhole](https://github.com/Rejean-McCormick/kOA-Wormhole) | `C:\mycode\kOA_Digital_Ecosystem\kOA-Wormhole` | [Wiki](https://github.com/Rejean-McCormick/kOA-Wormhole/wiki) · `C:\mycode\kOA_Digital_Ecosystem\kOA-Wormhole.wiki` |

**Workflow** owns a design/training simulator and Codex for role handoffs, dependencies and interruptions; it does not authorize live work. The supplied source reports 1.2.1, while the [observed GitHub main package](https://github.com/Rejean-McCormick/kOA-Workflow/blob/831d721e632e7dc14f53ec08a3bf08c197d00152/package.json) reports 1.1.0.

**Wormhole v2** is an offline navigation and role-visibility prototype for search, destination selection and context return. Its [pinned source ledger](https://github.com/Rejean-McCormick/kOA-Wormhole/blob/88f1c2ed1e4518d902b4b86270d3ca73993ddf26/SOURCES.md) and supplied README describe a Workflow Studio 1.1.0 embedded artifact, candidate mappings and owner-controlled access. Discovery is not admission, authorization, or deployment; product owners retain route and operation authority.

Both identities are additional, not new canonical architecture roles. Wiki clones are associated documentary checkouts, not independent code identities. Local Git origins, exact local HEADs, Wiki Git revisions and full snapshot-to-remote equivalence remain unverified. See [dated repository and snapshot evidence](workflow-wormhole-repository-observations-2026-12-21.v1.json). No owner product code was published or integration qualified by this registration.

**Current declared scope:** 55 canonical + 30 additional Git identities + 3 companions + 11 explicit local-only code roots = **99 code roots**, subject to local audit.


## Text-based Git documentary portfolio — 2026-12-21

The supplied `01-Text_Based_Git` snapshot contains 20 registered documentary repository roots, 7 associated Wiki checkouts, and 2 local-only dossiers without a verified remote. The existing `supplemental_git_checkouts` section of [the additional register](additional-repositories.v1.json) now includes Guild, Construire-Efficacite-Quebec and its Wiki. The snapshot establishes local content, not a clean Git checkout or exact HEAD. The previously reported checkout identities remain historical; a fresh Git root/origin check is required before any Git operation. Commons and Webby Awards are recorded separately as `text_based_local_sources` with no attributed remote.

Doc Server reads these explicit roots as a new **Text-based Git** documentary working context, attaches Wiki rows to their declared parent (including the retained historical Kristal_Farms Wiki identity), and uses a bundled documentary fallback when C0 is unavailable. The 55-role C0 baseline and authorized code-capture perimeter do not change. No architecture admission, publication, remote mutation, or qualification is implied. [Rendered inventory](repositories.md).


## GitHub owner reconciliation — 2026-12-21 (read-only)

The [dated GitHub observation](github-owner-reconciliation-2026-12-21.v1.json)
records the accessible public owner namespace from paginated GitHub API search:
**115 distinct repositories (112 not archived, 3 archived)**. The 55 canonical
identities all appear in that observation. The supplied later ZIP already
contained Guild and Construire-Efficacite-Quebec; both remain supplemental
documentary entries with their existing reported roots. No duplicate is created.

| Registry scope | Public owner identities observed |
|---|---:|
| Canonical target roles | 55 |
| Additional selected Git identities | 25 |
| Engineering companions | 3 |
| Supplemental documentary Git identities | 21 |
| Newly recorded remote-only identity observations | 11 |
| **Total** | **115** |

The additional registry now includes `remote_identity_observations` for the
remaining 11 identities; [rendered inventory](repositories.md) and the
[reader navigator](../guide/portfolio.md) expose them without duplicating the
canonical registry. This section is not a selection list for Doc Server code
exports or GitSink. Identity metadata comes from GitHub; role descriptions are
from observed owner READMEs where available. No role is invented for the empty
Kristal-Kollection repository or unavailable Omni-Wiki and OurAI READMEs.
The existing local naming declaration for Daat_Diag and the previous
Konductor-Diag snapshot provide reported path hints; local origin, HEAD and
Wiki Git revisions remain unknown. No new local root is enrolled.

The public default-branch package declarations identify Konductor as
`0.4.0.dev0` and Konductor-Diag as `0.2.0`. Daat_Diag's README describes 1.4.0
and no active connection. These are remote documentation/source observations,
not production deployment or newly qualified integration.

Konnaxion-LevelUpDiag and Konnaxion-SecurityDiag are archived on GitHub and
remain functionally consolidated into KonnaxionDiag; Kristal-Reference is
archived. LevelUpDiag-Kristal is not archived but remains a historical
predecessor consolidated into KristalDiag. Existing documentary lifecycle rules
are preserved; remote availability and lifecycle are distinct.

Eight declared non-Wiki identities (Ariane, Astro-App, Business-Plan, Kamel,
kOA-International-Strategy, SwarmCraft, theophile-mini-site and
Voxtral-Audiobook-Studio) returned HTTP 404: **not found or inaccessible**.
Do not delete local observations or infer repository deletion. The 35 explicitly
declared owner Wiki checkout identities in the supplemental register are
excluded from the GitHub repository count and are not reverified by this audit.
Private or inaccessible repositories may exist outside the observed scope.

**Selected code-discovery scope stays 99 declared roots:** 55 canonical + 30
additional + 3 companions + 11 explicit local-only code roots. The dated
remote-only observations and supplemental documentary rows are not additional
authorized code-capture roots. Existing snapshots, architectural role counts,
contracts and owner authority stay unchanged. No repository was cloned, pushed,
published, qualified or activated.

[Validation record and safe overlay instructions](../audit/2026-12-21-github-owner-inventory-validation.md).

## Legacy medical retirement — 2026-12-23

Operator decision: both MediKristal and MediKristal-LevelUpDiag- are obsolete. The documentary lifecycle policy excludes both from active catalogue and code capture; recorded Git identities and historical snapshot evidence are retained. The 100 declared historical/current roots now yield 98 selectable roots (54 canonical, 29 additional Git identities, 4 companions and 11 local-only roots), subject to local availability. See [Klinik transition](KLINIK_TRANSITION.md). No GitHub archive or deletion is performed.

## OrKestra — local snapshot observation (2026-12-25)

The existing [additional register](additional-repositories.v1.json) now includes LocalSnapshot/OrKestra as an **unselected** source observation under unselected_local_snapshot_observations. No GitHub identity, exact commit, code-capture enrolment, Git operation, publication or owner qualification is inferred. The 55 canonical roles, 100 historical/current code roots and 98 selectable roots from the preceding retirement reconciliation are unchanged. [Source evidence](orkestra-observation-2026-12-25.v1.json) and [composition scope](../2-Technical-Reference/40-integration/orkestra/README.md).

## Kosmark — 25 December 2026 active identity and source root

[Kosmark 5.0.0](../2-Technical-Reference/40-integration/kosmark/README.md) replaces the earlier local-only `LocalSnapshot/Konnaxion-Universe-Worlds-Manager` selection with `LocalSnapshot/Kosmark` at `C:\mycode\Konnaxion\Kosmark`. The prior root remains historical; the documentary policy resolves it to the single current entry. The supplied archive and owner README establish the declared path and version, not live filesystem or Git verification. Existing read-only local capture selection is retained for this same project; no new GitHub or Wiki identity, GitSink permission, owner contract adoption, qualification or publication follows. The [source ledger](kosmark-observation-2026-12-25.v1.json) is separate from prior scans and frozen OrKestra evidence. The 55-role baseline and 100 historical/current roots (98 selectable) remain unchanged.

## OrKestra — source and owner Wiki follow-up (2026-12-28)

The existing unselected LocalSnapshot/OrKestra row now records the historically operator-reported source publication and the user-reported separate OrKestra Wiki checkout. See the [generated repository inventory](repositories.md) for the two checkout roots and [dated observation](orkestra-use-and-wiki-observation-2026-12-28.v1.json) for evidence. The historical null GitHub fields describe the original snapshot only; the follow-up is not enrollment, a verified current Git origin or publication authority. The Wiki is associated documentation, not another owner or selected code root. No canonical role, selected capture root, GitSink rule or target file changes.

## Konstallation XKore — 29 December 2026

The existing additional-repositories register now records the separate XKore application and associated Wiki checkout declared by the operator. [Dated declaration and source observations](konstallation-xkore-observation-2026-12-29.v1.json) · [Owner boundaries and paths](../2-Technical-Reference/40-integration/konstellation/xkore-2026-12-29.md). This is not a canonical role, GitHub verification, selectable code-capture enrollment or publication/qualification authorization. Existing Konstellation identities remain intact.
