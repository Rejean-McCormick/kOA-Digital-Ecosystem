# A12 — Contract discovery and owner review

C0 coordinates the catalogue. IK owns internal cross-product protocols; Daat external integration protocols; domain and platform owners retain their contracts. ADR-0010 still applies. The initial 33 A11 entries remain intact.

An owner can provide `contracts/contract-catalog.v1.json` in a registered checkout. Format `koa.owner-contract-catalog.v1` and fallback `contracts/contract-catalog.a11.json` remain supported. The [schema](owner-contract-catalog.v1.schema.json) describes shape; actual files, exact SHA-256, safe paths, copy relations and pin manifests, collisions and authorities require verification too. Unknown version is `null`. The [policy](contract-discovery-policy.v1.json) recognizes UCKK as a logical participant rather than a Git repository. Other identities remain open to review.

## Review workflow

1. In kOA-Diag A14 select Contracts, load the correct root and use discovery's explicit Observe repositories action. Review coverage, candidates and declarations.
2. Discovered files are not authority evidence. Verified conflict-free owner declarations may produce `NEW_REVIEW` or `CHANGE_REVIEW`. Removal is review, never automatic deletion.
3. Select proposal rows and prepare the private C0 proposal. It binds the base catalogue and policy SHA-256, selected IDs and candidate registry. Source bytes/proposals are rechecked; stale input is refused.
4. Owner and C0 review authority, versions, consumer obligations and positive/negative native evidence before adoption. Preserve prior revisions, historical decisions and existing copy obligations. A12 does not write the canonical registry, commit or release.

## Matrix, limits and evidence

Roles OWNER/SOURCE/TARGET/COPY represent existing C0 references, distinct from dependency edges. `INDEXED` is not adoption or deployment. Exact historic flow matching requires the declared pair and profile name/version; pair-only matches are suggestions. Rejected flows remain rejected. Unknown endpoints remain unknown.

Discovery is bounded to descriptor names (JSON Schema, OpenAPI, AsyncAPI, profiles, protobuf/Avro and contract manifests). Only explicit JSON version fields are read; other formats are not assigned invented versions. Technical, archive, backup, test, example and nested-repository paths are excluded. Limits remain visible. No network crawl or owner execution. Candidate files are never presumed canonical.

Private dossiers and generic AI mandates enumerate sources, hashes and native proof requests. They do not authenticate signed Daat_Diag or other specialist evidence; trust anchors and attestation import are separate work. A7 and owner diagnostics remain independent. A12 metadata handoff requires separate private consent from A9/A11; no contract bodies, mandates, Git or public Pages writes. Coverage remains PARTIAL, qualification NOT_EVALUATED. See [current companion workflow](KOADIAG_OPERATIONS.md).

## A16 consolidation (consumer workflow)

The diagnostic groups observations by raw SHA-256 and retains all paths, potential baseline references and coverage gaps. Identical bytes do not establish ownership, copy direction or compatibility. The owner review campaign is private, dated and requires confirmation; it does not change the canonical registry or historical decisions. Owner returns must use native authority, the existing catalogue schema and exact current proof; no new adoption is implied.

A17 consumes A16 owner campaign packets and stores signed returns in kOA-Diag for independent local review. No automatic adoption or change to this policy, catalogue, historical decisions or Audit projection. See [current companion operations](KOADIAG_OPERATIONS.md).

A18 adds an explicit qualification-readiness assessment of current versions, contract references, directed flows and owner-context-bound signed returns. READY_FOR_E2E is a blue readiness state, not independent E2E or compatibility. A separately confirmed minimal Audit projection remains private. C0 catalogue and authority policy are unchanged. See [qualification readiness guide](https://github.com/Rejean-McCormick/kOA-Diag/blob/main/docs/en/QUALIFICATION_READINESS.md).
