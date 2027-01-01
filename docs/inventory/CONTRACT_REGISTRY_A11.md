# C0 contract catalogue — A11 candidate

C0 is the single discovery point, not the sole contract authority. The initial
catalogue is derived from the six user-supplied snapshots dated 2026-12-01.
It is partial and has no independent qualification. Exact Git revisions and
owner adoption must be established separately. The `owner` field identifies
the repository hosting the reference, not an assignment of all business rights.
C0-hosted artifact schemas are documentary coordination references.

- IK: internal cross-product interactions, selected profiles and generic wire
  protocol, with explicit owner-specific adoption. Preserve ADR-0010 and the
  existing kOA-Linux platform contracts. `INDEXED` means listed in IK's active
  profile index, not an integrated deployment or receiver adoption.
- Daat: external integration, local mapping/admission, rights and provenance;
  external source and domain owners retain authority. Its own prototypes are
  marked as such. No generic external ingress profile or semantic authority is
  implied; the existing portable v6 IK profiles retain their exact scope.
- Domain and platform owners retain their contracts. Other owners are not
  exhaustively inventoried by these snapshots.
- Daat's two sets of IK pinned files remain derived artifacts; the catalogue
  maps each to its actual IK file. The Kristal v6 lock is an upstream pin,
  not an IK-owned Kristal standard. Native hashes remain exact bytes.
- The historic C0 interface registry and local kOA-Diag flow decisions remain
  separate. A directional flow is not evidence of a software dependency.

The catalogue records the snapshot SHA-256 of each reference. An owner change
requires an explicit review of the authoritative contract, its new version,
consumer obligations, and positive/negative native evidence. Do not change a
pin merely to silence a warning. Unknown version is represented by null, never
an invented product version. The owner catalogues are initial reference exports;
changes to them are review triggers, not automatic approval or adoption.

To add another domain owner, review its actual canonical files, repository ID,
version and declared consumers, then extend the catalogue and its owner export.
Preserve old revisions and historical flows. A11 does not automatically crawl
unregistered owner files. kOA-Diag observes only declared references, and Audit
receives only metadata with explicit separate private consent.

Daat_Diag remains the specialized Daat verifier: its signed owner claims, trust
anchors, positive and negative fixtures, expiry and exact revisions cannot be
replaced by this catalogue's static checksum observations. No new trust anchor,
release permission, Git operation or Pages publication is created here.

## A12 extension

See [A12 contract discovery and owner review](CONTRACT_DISCOVERY_A12.md).
A12 scans for candidates, verifies owner declarations and produces private
registry proposals; the A11 baseline remains unchanged until explicit review.

## Current operator route

Use the [A14/A15 companion guide](KOADIAG_OPERATIONS.md) for direct Contracts, Mandates, Matrices and Private reports navigation. This does not change registry bytes or qualification.

## Additional owner candidates — 2026-12-16

The existing catalogue includes an `additional_owner_candidates` section referencing the dated offline source metadata for Kor, Khorus and Inkuisite. It is separate from the original canonical `contracts` index; it does not claim normative owner authority or active IK entries. Kor now has a verified public GitHub repository identity (local origin and HEAD remain unknown). KorDiag has a separate verified public GitHub repository identity; local origin and HEAD remain unverified; its four diagnostic artifact/seal references do not constitute a qualified integration or release gate. The Orgo binding has copied upstream profile material and must be compared with the authoritative Orgo/IK revisions independently. See [coordination supplement](../2-Technical-Reference/40-integration/kor-khorus-inkuisite/README.md).

## Read-only reconciliation of the 22 December 2026 observation

The historic candidate remains unchanged. The unapproved review list in `reference-drift-2026-12-22.json` records four documentary differences, bound to their original hashes and the exact registry. It cannot override strict validation. The ADR-0010 boundary, the authority map, contract map and non-normative interfaces inventory need individual owner decisions. Compare the previous approved bytes and versions before changing a pin.

Run `python -B scripts/reconcile_contracts.py C:\mycode` against the actual portfolio. It checks all 103 reference occurrences, including copies and owner candidates. It returns 0 for exact agreement, 2 for the listed differences alone, and 1 for missing or newly changed files. The optional `--json` prints per-file details. This is supplementary to both native registry commands. The historical `--additional-only` check cannot validate the original catalogue. No candidate is promoted.

Run `python -B scripts/validate_reprise_scope.py <extracted-manifest>` to verify the canonical inventory against actual code archives. Data-only inventory entries do not supply code coverage. Unselected identities never become successful by matching an aggregate count.

## OrKestra dated local-schema observations (2026-12-25)

[Source ledger](orkestra-observation-2026-12-25.v1.json) indexes exact draft schema and contract file digests from the owner snapshot and prepared successor ZIP. This is separate from the historical A11 candidate catalogue of native-owner references; no owner schema is copied or promoted to a bilateral adopted contract.
