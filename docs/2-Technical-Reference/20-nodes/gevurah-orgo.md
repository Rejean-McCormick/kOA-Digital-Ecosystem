# Gevurah — Orgo workflow and operational boundary

**Current scope (2026-12-12, operator-declared):** Daat is the external-system interoperability boundary. No Daat connection is currently active. Internal owner-to-owner interactions use explicitly adopted contracts and IK where applicable; Daat is not a mandatory internal intermediary. Historical v6 routes and local adapter capabilities are retained as references, not as deployed connections or qualified integrations. See the current status record.

Orgo owns governed work represented as Signals, WorkflowVersions, Cases, Tasks and IntegrationOperations. It is **not** the universal control plane for Konnaxion decisions, Kristal epistemic states or kOA-Linux host activation.

## Responsibilities

- persist/normalize accepted Signals;
- evaluate published WorkflowVersions deterministically;
- create/update Orgo-owned Cases and Tasks;
- route internal actions through Orgo domain services;
- represent durable external effects as IntegrationOperations;
- deliver external effects through durable outbox/worker infrastructure;
- preserve correlation/idempotency and reconcile terminal receipts;
- record operational evidence and audit for Orgo-owned state.

## Konnaxion boundary

A finalized Konnaxion DecisionRecord can request governed work through the Interaction Kernel `governance.decision.execute` Profile. Orgo validates/adopts the request and mutates only Orgo state.

Operational impact can be published back using `accountability.impact.publish`.

## Kristal boundary

Orgo can request Kristal work through an IK Profile routed to Daat. Orgo does not reinterpret validation, valuation, authority recognition or Reader Policy.

## Invariants

```text
Case status         ≠ Konnaxion decision status
Task status         ≠ Kristal assertion status
IntegrationOperation status ≠ Task status
accepted            ≠ succeeded
```
