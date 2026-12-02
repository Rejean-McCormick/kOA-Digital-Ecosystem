# FC-20 — Medical knowledge under separate safety governance

**Classification:** `TARGET_DESIGN` — final-system requirement, **not proof of integration or deployment**.

**Inherits:** [System model](../00-system-model.md), [authority](../01-authority-and-ownership.md), [contracts and receipts](../02-contract-and-receipts.md), [failure rules](../03-state-trust-and-failure.md).

## Functional promise

**Owner(s):** Klinik / MediKristal-LevelUpDiag- (legacy engineering verifier; Klinik qualification pending).

**Initiator:** An authorized domain operator requests attributable medical-domain information.

**Expected result:** An explainable, progressively narrowed set of diagnostic hypotheses subject to clinical/privacy policies.

## Nominal end-to-end behavior

| Step | Stage | Required outcome |
|---|---|---|
| 1 | Admit purpose/actor | Scoped owner state and evidence receipt; no hidden mutation of other systems |
| 2 | Resolve permitted knowledge | Read a pinned Kristal Pathologie reference from kristal-public; no mutation of the public reference |
| 3 | Apply cumulative overlay | Record private observations; apply logical exclusions, probabilistic updates and configurable thresholds; unknown evidence is not negative evidence |
| 4 | Review diagnostic projection | Konstellation visualizes remaining hypotheses and traceable exclusions; clinician reviews residual uncertainty |
| 5 | record. | Scoped owner state and evidence receipt; no hidden mutation of other systems |

## Interfaces and authority gates

**Target boundary references:** TBD; read-only Kristal Pathologie integration and external clinical systems are not yet qualified. These identify candidate or scoped adopted contracts; they do not certify complete multi-owner deployment. Producer disclosure and receiving-owner admission are separate decisions.

Where no exact interface is adopted, keep `TBD` rather than inventing a protocol ID. All privileged effects must be checked at the actual enforcing owner.

## Failure, privacy and forbidden shortcuts

Engineering PASS never equals clinical certification; missing consent or patient isolation blocks use. The current Klinik prototype is not clinically validated.

Owner-specific tenant/actor identity, source classification, integrity checks, replay and correction must be preserved. No debug dashboard or public documentation site may disclose private content.

## Definition of done — acceptance and negative tests

Privacy/tenant/clinical safety and stale-evidence negative test expectations. Check correction/replay, formal exclusion validity, probability calibration, unknown evidence, and separation of public knowledge from private overlays.

To qualify the full chain, pin both producer and consumer revisions and execute negative fixtures, recovery and idempotency scenarios. An owner code snapshot alone does not demonstrate running behavior.

## Required code and contract alignment

Demand independent clinical, institutional and regulatory approval before real patient effects. The legacy verifier has no implied Klinik compatibility. See [Klinik](https://github.com/Rejean-McCormick/Klinik) and its [wiki](https://github.com/Rejean-McCormick/Klinik/wiki).

## Source anchors and verification boundary

See the [repository portfolio](../../PORTFOLIO.md) and [snapshot reconciliation](../../SNAPSHOT_RECONCILIATION.md) for source member names, hashes, declared local roots and evidence limitations. Contract boundaries are catalogued in [the C0 target ledger](../../BOUNDARIES.md). This is intended final behavior, not evidence of a currently operational multi-repository integration.
