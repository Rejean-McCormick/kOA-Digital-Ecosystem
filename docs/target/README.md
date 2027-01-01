# Final-system architecture — C0 coordination

**Classification:** `TARGET_DESIGN`. This directory documents the **intended final kOA system** and how its owner-governed capabilities compose. It is not a claim of deployment, a superseding owner contract or permission to publish.

For a task-oriented introduction covering also additional projects and companions, see the [ecosystem guide](../guide/README.md). It does not alter the 55-role/24-chain/26-boundary target model.

## Start here

1. [Complete functional-chain specification](functional-chains/README.md) — 24 bounded capabilities and shared rules.
2. [Target architecture and authority](architecture.md) — functional zones, owners, trust boundaries.
3. [Cross-owner journeys](journeys.md) and [functional scenarios](functional-chains/04-cross-chain-compositions.md).
4. [55-repository portfolio](PORTFOLIO.md), [machine-readable source](portfolio.v1.json), [chain coverage](functional-chains/05-repository-coverage.md).
5. [26 target boundaries](BOUNDARIES.md) and [full interface traceability](functional-chains/11-boundary-traceability.md).
6. [Independent qualification](functional-chains/06-qualification-and-acceptance.md), [release/deployment profiles](functional-chains/09-reference-deployment-profiles.md).
7. [Code-alignment instructions](CODE_ALIGNMENT_INSTRUCTIONS.md) and [functional backlog](functional-chains/07-code-alignment-backlog.md).
8. [Code snapshot evidence and limitations](SNAPSHOT_RECONCILIATION.md); [adjacent projects](adjacent-projects.md); [actual implementation maturity](../status/current.md).

## Design rules

The [essential accessibility layer](functional-chains/10-quality-attributes.md) applies across all 24 chains. Every user-facing journey must be operable by a blind person using a keyboard and screen reader, including when the journey crosses product boundaries.

C0 owns documentation and safe evidence navigation, **not** operational or canonical product state. Research, custody, mapping, semantic authoring, diagnostics, release permission, public publication, runtime activation and presentation are separate decisions. Konnaxion owns finalized civic decisions; Orgo owns real Cases/Tasks. Source evidence and external Q/P never automatically become canonical KQ/KP.

**Evidence discipline:** a file hash proves supplied bytes; a product test proves only its named environment and version. Exact bilateral fixtures, owner approval and host observations are required before integration or deployment claims. The supplied new central snapshot omitted this `docs/target/` source tree even though its README and tests referenced it; this branch restores a fresh target set and records provenance in [the reconciliation note](SNAPSHOT_RECONCILIATION.md).
