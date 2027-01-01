# Kor, Khorus and Inkuisite — C0 owner-source reconciliation

**Date:** 2026-12-16. **Classification:** OBSERVED_SNAPSHOT for supplied owner source files and recorded test reports; PROPOSED for new receiving-owner handoffs; UNKNOWN for exact live Git state. C0 coordination only. The 55-role / 24-chain / 26-boundary target baseline and 14-node publication graph remain unchanged. No owner code, operator credentials, approved wire contract, deployment, release or public-write authorization is introduced.

## Identity, versions and evidence

| Product | Observed version / source | Recorded identity and scope |
|---|---|---|
| Kor | 0.7.0 / `pyproject.toml` and service OpenAPI | [Rejean-McCormick/Kor](https://github.com/Rejean-McCormick/Kor): public repository identity verified 2026-12-16; operator-reported Git marker `C:\mycode\Kor\kor\.git`; local origin and HEAD unknown |
| KorDiag | 1.3.0 / `pyproject.toml` and manifest | [Rejean-McCormick/KorDiag](https://github.com/Rejean-McCormick/KorDiag): public repository identity verified 2026-12-16 after operator creation; snapshot root `C:\mycode\Kor\KorDiag`; local origin and HEAD unverified |
| Khorus | 0.6.4+range.1 / `package.json` (README heading predates latest iterative notes) | Previously registered Rejean-McCormick/Khorus; existing identity status unchanged |
| Inkuisite | 0.1.0 / `pyproject.toml` | Previously registered Rejean-McCormick/Inkuisite; existing identity status unchanged |

The [dated offline observations](../../../inventory/owner-source-observations-2026-12-16.v1.json) identify exact archives, external index capture times and representative source SHA-256 values. They do not establish local Git HEAD, local origin, signatures or compatibility; the separate GitHub metadata observations verify Kor and KorDiag repository identities/visibility only. Existing 53/55 archive surveys remain historical. The [additional inventory](../../../inventory/additional-repositories.v1.json) records Kor under its verified GitHub identity (previously `LocalSnapshot/kor`) and KorDiag under its separately verified public diagnostic repository identity. Resolve and verify local Git origins before GitSink, publication or architectural admission.

## Kor — personal mobile access, not a second work engine

Kor owns device identity, human-facing projection/delivery, owner-derived navigation, attention, device capture, secure local storage and queues. Konnaxion and Orgo retain their Worlds, permissions, business state and outcomes; Interaction Kernel owns canonical cross-system interaction semantics where adopted. A local UI success never establishes an owner-domain success.

The 0.7.0 snapshot contains a Python 3.14-targeted service and native Android source. It accepts `kor.surface/1.0`, `1.1`, and `1.2`, including adaptive blocks, stable World navigation, lexicographic A0–A7 attention, freshness/expiry policy, sensitive-action failure closed, encrypted drafts, photo/audio/file/QR/foreground-location capture, optional FCM, WorkManager recovery, OIDC Authorization Code + PKCE and FR/EN chrome. These are source capabilities, not verified real-device behavior. No background-location authorization is implied. Korio `korio/2.0` is a human semantic projection of IK, not a replacement authority envelope; pending interactions retain the full IK envelope and distinguish transport, admission and business outcome.

The concrete `deployments/orgo/` adapter and checksum lock pin the supplied IK 1.1 material and Orgo-owned `orgo.work.status.submit/1.1.0`; only this scoped profile is admitted by that binding. The supplied material is a consumer-side pinned copy, not proof of newer authoritative Orgo/IK releases. Configuration pins the destination and requires the authenticated Kor subject to match authority context, and validates the returned receipt. Other owner publishers and deployment binding choices require independent evidence. A Koali headless integration descriptor exists; activation is not inferred.

The local Koali descriptor includes an authenticated, read-only check of the configured loopback Orgo session and organization. kOA-Diag and LevelUpDiag-Koali can check that connection independently of Kor's process health. Device push and an accepted work-status interaction each require their own evidence.

The owner validation record reports 48 targeted service tests and 22 schema checks, predating the Python 3.14 migration. Android compile/lint, target Python full suite, real device, Play/privacy/security and bilateral current owner conformance are not established by that record. Validate `tests/test_orgo_binding.py` against exact current pins, with unauthorized scope, stale surfaces, rejected actions, divergent replay and terminal receipt handling covered.

## KorDiag — independent diagnostic companion

KorDiag 1.3.0 is a standalone external-target diagnostic tool, not a module embedded in Kor. It selects dependency-aware campaigns and isolated workers K00–K10: self-integrity, target context/toolchain, architecture, contracts, service tests, security, Android, integration, runtime, release and optional ecosystem context. K01 follows Kor's declared Python requirement (3.14 in the observed Kor source). Baseline is principally static; other campaigns can execute native target tests/builds. Android build and network are disabled by default. Reports live under the separate diagnostic control directory; before/after Git state is checked. It does not apply fixes or install dependencies automatically.

The Tandem evidence-integrity code seals each level report, validates campaign completeness, subject/evidence/qualification digests and verdict consistency through read-only `verify-run`, and allows an independently preserved expected summary SHA-256. A digest stored with the report is not an authority signature; missing or unsealed historic results must not be deemed verified. A valid WARN remains WARN. KorDiag observes owner-local diagnostics; Kor, Orgo, Konnaxion and IK retain normative contract/release responsibilities, while kOA-Diag retains wider C0 observation. The 21 current-snapshot local unit tests passed during this isolated comparison (historical owner validation October 3 reported 9/9); no actual target diagnostic run, deployment or independent release qualification was performed. Existing private run logs/configuration are not copied into C0.

The operator explicitly declared `Rejean-McCormick/KorDiag`; GitHub REST metadata subsequently confirmed the public repository. The supplied snapshot establishes its root only: no local Git marker, origin or HEAD is inferred. Its four observed diagnostic references in the C0 candidate catalogue are `kordiag.report.v1`, `kordiag.summary.v1`, the unversioned qualification-binding schema and `kordiag.local-sha256.v1`. An independently authorized, scoped native campaign and separately verified evidence identity are prerequisites to any cross-owner promotion.

## Khorus — independent local vocal studio

Khorus owns local song/repertoire selection and approval, practice reference transitions, pitch/rhythm diagnostics, coach and solfege sessions, local reports and voice-range observations. It is not a curriculum, certification, clinical diagnostic or automatic voice-type classification service.

The observed source is a TypeScript browser app (Node >=22 build, IndexedDB local profiles). It includes MusicXML/MXL, MIDI and UltraStar import, prototype .khorus melody transfer, guided and synchronized practice, experimental free alignment, local repertoire additions, rhythm diagnostics, audio options, optional experimental SwiftF0 and OSMD, solfege, and separate voice-range exploration (range.1). VoiceRangeRecord v1 stores explicitly saved observed MIDI notes by local profile; no raw PCM is retained for that record. Reported range is not comfortable tessitura or a clinical measurement. The prototype song ZIP uses `khorus-song-prototype-1`, draft-on-import approval and unknown redistribution rights; design-only types are not external contracts.

Owner release note `docs/36-RELEASE-v0.6.4-range.1.md` reports 214 Node tests, successful compile/typecheck and blocked range browser smoke. Browser/IndexedDB/microphone and human-voice accuracy for this path are not established. A future Ekole learning context may use Khorus, but no authenticated teacher/student account link, competency exchange, score equivalence with Inkui, or external wire profile is observed. Keep standalone use, consent, local retention/deletion, repertoire rights and independent practice vs. formal assessment.

## Inkuisite — independent exam workshop

The December 8 [Kamel / Inkui user-decision supplement](../kamel-inkuisite/README.md) remains the target authority position: standalone first (Ekole as first intended environment, future UCKK hosting). Inkui owns instruments, approved items, exams, criteria, attempts, grading, human review, source results and feedback. Ekole owns its longitudinal learning context and pedagogy; CertifiKation is the intended connected multisource registry for accepted results, recognition and certification, not an exclusive examination engine. Registry rejection or unavailability must not erase local Inkui results. No evaluation is mastery by default; Orgo Task completion and Kidaxion messages are not automatically learning proof.

The v0.1.0 local Python >=3.10 engine has SQLite attempts, CLI/browser workshop, reproducible selection, QCM/decimal/text correction and human rubric review, public student/private exam separation, and replayable provenance. The Ekole `qc.learning-item-bank/1.0` import includes 202 banks / 2,183 draft items with no automatic approval. A real SemantiK SDK adapter can prepare a candidate `inkui-feedback-1` request; released profile, runtime rendering, multilingual/Kristal mapping and exact Moodle connector remain unqualified. No multi-user authenticated school deployment is asserted. `inkui.result/1.0` preserves provisional/complete result and non-inferred mastery; registry acceptance uses receiver-owned rules and an agreed format still TBD.

The supplied historical validation JSON reports 44 tests in October; 46/46 current-snapshot Python unittest tests passed in the isolated December 16 comparison. No browser, live SemantiK render, authenticated Moodle/UCKK or CertifiKation test was run. December 8 references to owner docs 08/09/10 are absent in the December 16 ZIP; preserve the prior user decisions and verify owner documentation separately. Current source anchors include `docs/04_INTEGRATIONS.md`, `docs/EKOLE_ORGO_PREUVES_SYNC.md`, `schemas/result.schema.json`, `inkui/grading.py` and `docs/validation-results.json`.

## Logical relationship view (not a deployed topology)

```mermaid
flowchart TD
  KD[KorDiag] -. diagnostic observations .-> K[Kor]
  KO[Konnaxion owner] -. authorized surfaces .-> K
  OR[Orgo owner] -. authorized surfaces .-> K
  K -. pinned scoped IK interaction .-> OR
  EK[Ekole] -. draft bank and possible host .-> IN[Inkuisite]
  UC[UCKK future host] -. candidate .-> IN
  IN -. authorized source result; format TBD .-> CE[CertifiKation]
  IN -. reviewed evidence; no mastery inference .-> EK
  EK -. possible local practice .-> KH[Khorus]
  KH --> LP[Local practice profile]
```

No new mandatory IK or Daat intermediary, shared database writes, or canonical projection ownership is proposed. The [existing contract catalogue](../../../inventory/contract-registry.v1.json) records additional owner candidates with archive-file fingerprints; it does not relocate normative schemas or modify the original active contract index. The [port registry](../../../../config/local-dev-ports.v1.json) records observed defaults only: Kor standalone 8080, Koali Kor 8305 with Orgo Koali API 21115, Khorus 4173 (potential conflict with Koali Spaces legacy default), Inkui 8871. No new assignment or runtime migration is authorized.

## Work items and acceptance gates

| Work | Responsible owners | Evidence status / dependency | Required acceptance (positive and negative) |
|---|---|---|---|
| Kor identity and scope | C0 + Kor | OBSERVED_SNAPSHOT; exact origin unknown | Verify reported root, local origin and HEAD against the confirmed public repository; reject mismatched origin; no automatic GitSink enrollment |
| Kor mobile publication and owner action | Kor + Konnaxion + Orgo + IK | Source implementation observed; bilateral adoption UNKNOWN | Pinned producer/consumer surface and receipt tests; reject stale/unauthorized actions, divergent replays, invalid subject and non-terminal success; ensure offline recovery, no domain write in Kor |
| KorDiag diagnostic evidence | KorDiag + Kor; C0 and relevant receiving owners | Source and 21 local unit tests observed; actual target campaign UNKNOWN | Confirm target identity, exact owner/diagnostic revisions, reject tampered/missing/unsealed evidence and false PASS; distinguish observed verdict from admission and release |
| Kor deployment and Android | Kor + Koali | Descriptor and code observed | Python 3.14 suite and real device build/use with scoped identity, consent, capture deletion and security/privacy review; reject invalid endpoint or tampered lock |
| Khorus local and optional educational context | Khorus + Ekole | Source and owner-local report; handoff PROPOSED | Browser/mic/IndexedDB, consent and profile separation; reject invalid/rights-unknown import for redistribution; no score-to-competency conversion |
| Inkui host and content | Inkui + Ekole + UCKK | Local tests; host PROPOSED | Keep offline exams working, verify authenticated host version/subject, approved bank and corrector role; deny private answer exposure and unapproved items |
| Inkui receiver and feedback | Inkui + CertifiKation + SemantiK + EkoH where adopted | Candidate, receiver format TBD; no runtime render claim | Exact source result provenance, admission and correction/withdrawal, provisional handling, replay/conflict and no inferred mastery; reject demo/unauthorized records; qualify profile and multilingual feedback separately |
| Central target and graph reconciliation | C0 + affected owners | BLOCKED on complete target corpus and owner decisions | Review portfolio, functional chains, boundaries, public architecture projection, wiki generation and graph publication contract together; no independent graph admission |

The December 16 C0 archive omitted `docs/target/`. This update complements, never reconstructs or overwrites, the target files or established historical registries. Run the complete local C0 validation suite on the actual checkout before considering a later, separately reviewed target admission. Nothing here authorizes commit, push, release, publication, service startup or credential use.
