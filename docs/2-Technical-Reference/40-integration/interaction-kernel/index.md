# Interaction Kernel integration

**Current scope (2026-12-12, operator-declared):** Daat is the external-system interoperability boundary. No Daat connection is currently active. Internal owner-to-owner interactions use explicitly adopted contracts and IK where applicable; Daat is not a mandatory internal intermediary. Historical v6 routes and local adapter capabilities are retained as references, not as deployed connections or qualified integrations. See the current status record.

**Protocol authority:** Interaction Kernel owner contracts

Interaction Kernel (IK) is a distributed cross-system protocol/Profile layer. It is not a central server, participant database or Kristal artifact store.

## Core protocol

Business classes: `command`, `query`, `event`. Protocol records include receipts/query results; boundary objects include ArtifactRef and ExportManifest.

ArtifactRef never transfers ownership, authority or validation status. ExportManifest identifies immutable boundary material; it is not permission to mutate the source database.

## Reliability

Reference semantics are at-least-once delivery + idempotent processing + reconciliation.

```text
same key + same semantic fingerprint       => idempotent replay
same key + divergent semantic fingerprint  => conflict / fail closed
```

## Current adopted/frozen profiles

Qualified Konnaxion↔Orgo:

- `governance.decision.execute/1.0.0`
- `accountability.impact.publish/1.0.0`

Current knowledge-contract baseline:

- `kristal.build.request/2.0.0`
- `kristal.artifact.ready/2.0.0`

Other profiles exist only where their owning boundaries explicitly adopt them.

## Architecture rules

- Konnaxion↔Orgo is direct by default; Kristal is not an automatic hop.
- Daat is the mapping/ACL boundary for IK-facing Kristal work.
- participant owners commit mutable state locally; IK does not require distributed cross-owner DB transactions.
- source-owned exports remain source-owned.
- Profile/schema versions used for conformance are explicit and immutable within their published version.

- `kristal.revision.request/2.0.0` is the aligned v6 revision boundary.
