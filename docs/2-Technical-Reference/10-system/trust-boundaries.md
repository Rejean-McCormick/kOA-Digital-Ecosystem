# Trust and authority boundaries

**Current scope (2026-12-12, operator-declared):** Daat is the external-system interoperability boundary. No Daat connection is currently active. Internal owner-to-owner interactions use explicitly adopted contracts and IK where applicable; Daat is not a mandatory internal intermediary. Historical v6 routes and local adapter capabilities are retained as references, not as deployed connections or qualified integrations. See the current status record.

Identity, authentication, policy authorization, resource admission, artifact verification, epistemic validation/recognition, release compatibility, privileged host operation and presentation state are distinct.

## Cross-system protocol
Where IK is adopted, the receiver authenticates/authorizes/adopts locally. IK admission is not Kristal validation and does not replace platform admission. IK transports protocol records and artifact references; it is not an authority database or artifact store.

## Operational/epistemic ownership boundary
Operational owners commit mutable domain state locally. An immutable export/snapshot may cross to Daat for epistemic compilation, but the live record remains owned by its source product. Kristal owns the derived epistemic artifact, not the source operational record. No boundary requires a cross-system distributed commit.

## Materialization boundary
Runtime Pack query structures are consumption materializations. They may optimize reads but cannot silently become writable operational authority or change assertion/validation/recognition state independently of their referenced Kristal source artifact.

## kOA-Linux release boundary
Release Set/channel compatibility is a platform release decision. It does not make an artifact epistemically valid or active.

## Runtime Pack boundary
`kristal_runtime` verifies/adopts the candidate and owns active Runtime Pack state. Required trust, compatibility, channel, downgrade/substitution and other checks fail closed for activation eligibility.

## Privileged host boundary
kOA Node Agent executes only narrow authorized node-local transitions. Successful authorization/resource admission does not by itself mean the active Runtime Pack record changed.

## Koali boundary
Presentation registration, rendering, readiness and Space activation do not grant product authorization, Kristal authority or host privilege.
