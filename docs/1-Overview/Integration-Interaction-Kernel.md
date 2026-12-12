# Integration — Interaction Kernel

**Current scope (2026-12-12, operator-declared):** Daat is the external-system interoperability boundary. No Daat connection is currently active. Internal owner-to-owner interactions use explicitly adopted contracts and IK where applicable; Daat is not a mandatory internal intermediary. Historical v6 routes and local adapter capabilities are retained as references, not as deployed connections or qualified integrations. See the current status record.

Interaction Kernel (IK) is the **selectively adopted system-of-systems protocol/Profile layer** for explicit cross-product boundaries. IK owns transport/profile semantics, not participant databases or epistemic state.

## Adoption rule

```text
IK profile defined
    ≠ profile adopted by every system
    ≠ profile qualified in every deployment
```

kOA-Linux keeps its own canonical internal/component contracts unless an owner explicitly adopts/maps an IK profile.

## Qualified Konnaxion ↔ Orgo profiles

- `governance.decision.execute/1.0.0`;
- `accountability.impact.publish/1.0.0`.

The qualified boundary covers durable delivery, Signal→Workflow→Case→Task execution, durable impact return, idempotent replay and divergent replay rejection. See [`../2-Technical-Reference/40-integration/orgo-konnaxion/index.md`](../2-Technical-Reference/40-integration/orgo-konnaxion/index.md).

## Knowledge-boundary profiles

The current frozen knowledge-contract baseline uses:

- `kristal.build.request/2.0.0`;
- `kristal.artifact.ready/2.0.0`.

These profiles connect EncyKlopedia/Daat/Kristal/UCKK contract surfaces. Their use does not transfer acquisition, epistemic or projection authority to IK.

## Rules

- Konnaxion↔Orgo is direct by default; no forced Kristal hop.
- Daat remains the mapping/ACL boundary for IK-facing Kristal work.
- Profile admission does not imply Kristal validation/recognition.
- Source-owned artifacts remain source-owned; ArtifactRefs identify immutable boundary artifacts without moving the live database record.
- IK must not create a distributed transaction spanning participant databases.
- Durable interactions preserve idempotency identity and terminal receipt semantics.

- `kristal.revision.request/2.0.0` is the aligned v6 revision boundary.
