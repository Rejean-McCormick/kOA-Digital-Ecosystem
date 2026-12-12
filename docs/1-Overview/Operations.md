# Operations

**Current scope (2026-12-12, operator-declared):** Daat is the external-system interoperability boundary. No Daat connection is currently active. Internal owner-to-owner interactions use explicitly adopted contracts and IK where applicable; Daat is not a mandatory internal intermediary. Historical v6 routes and local adapter capabilities are retained as references, not as deployed connections or qualified integrations. See the current status record.

Operations follow system ownership and explicit integration contracts rather than a single global pipeline.

## Cross-system flow

```text
Konnaxion <---- Interaction Kernel ----> Orgo
     \                                  /
      \------ IK Profiles to Daat ----/
                         |
                      Kristal v6
                         |
                  Runtime Pack / refs
                         |
           deployment activation owner
              (kOA-Linux when present)
```

## Operational rules

- no cross-system database writes;
- at-least-once delivery with idempotent processing and reconciliation;
- source-system domain state remains authoritative at its owner;
- Kristal compilation, validation, recognition, publication and activation are tracked separately;
- exactly one authoritative physical Runtime Pack activation owner exists per deployment;
- production/reference gates are Profile/policy decisions, not universal compile semantics.

Current product snapshots do not yet prove full IK adapter/conformance coverage. Runbooks must identify whether they describe implemented behavior or target migration behavior.
