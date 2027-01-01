# Kristal diagnostic identities and authority

**2026-12-01 — C0 documentary correction.** Evidence status: `OBSERVED_SNAPSHOT`. This note distinguishes product lifecycle from Git repository lifecycle and qualification. The correction supersedes the former documentary alias from LevelUpDiag-Kristal to Navigation; it does not supersede any dated test result or contract pin.

| Identity | Lifecycle / role | Declared local root |
|---|---|---|
| [LevelUpDiag-Kristal](https://github.com/Rejean-McCormick/LevelUpDiag-Kristal) | Historical v6 conformance harness (0.6.0), functionally consolidated from v7 | Unknown; do not associate with Navigation |
| [KristalDiag](https://github.com/Rejean-McCormick/KristalDiag) | Existing independent conformance and release-qualification examiner (C1); observed suite 1.0.0-alpha.4 targeting 10.0.0-draft.3.1 | `C:\mycode\Kristal\KristalDiag` |
| `LocalSnapshot/LevelUpDiag-Kristal-Navigation` | Distinct standalone local read-only diagnostic of kristal-public and Konstellation-Light; observed suite 0.1.1 | `C:\mycode\Kristal\LevelUpDiag-Kristal-Navigation` |

## Authority and scope

- **KristalDiag:** independent examination of exact candidate artifacts, contracts and evidence. Its owner documentation records consolidation of `levelupdiag_kristal@0.6.0` and `kristaldiag@0.2.0` from v7. The current captured suite targets v10 and retains independent qualification boundaries. A diagnostic PASS is not by itself C2 approval or permission to publish or activate.
- **Navigation:** K20 checks the collection index, K21 checks read-surface integrity, K22 checks Light catalog/pack alignment, and K23 reports Bootstrap drift and unresolved external C1/C2/C3/C4 evidence. No target code execution or network request is implied; no publication or activation. The manifest says 0.1.1 while `pyproject.toml` says 0.1.0; both observed values are retained, not reconciled by C0. The level numbers are specific to this suite.
- **Historical LevelUpDiag-Kristal:** documentary successor is KristalDiag; functional consolidation does not establish a Git rename, deletion, archival action, or an identical local checkout.
- **kOA-Diag:** separate cross-repository interface and evidence observation engine; not independent Kristal qualification.

## Documentary selection

The [documentary registry](documentary-sources.v1.json) maps the historical GitHub identity exclusively to the existing KristalDiag owner. Navigation has its own active local documentary identity and no asserted GitHub identity. Its prior local Git-marker observation is not a fresh filesystem check. Consumers should deduplicate KristalDiag against the canonical catalogue, retain Navigation separately when local source selection is supported, and never derive GitSink authorization from this policy. Doc Server's installed catalogue and fallback require separate verification; this update does not modify that application.

## Source evidence

| Supplied source archive | SHA-256 | Relevant members |
|---|---|---|
| `znapshot_KristalDiag_12011336.zip` | `bdd4f3be2684498ad1f88dacdb32d636c29ed8b812be18a4a106e70fdcd35e92` | `docs/CONSOLIDATION.md`, `kristaldiag_manifest.json`, `README.md` |
| `znapshot_LevelUpDiag-Kristal-Navigation_12011201.zip` | `4030016f69e2a824e81d4a24c23b739f8ffab23e7f80e424d90487fb830b1f74` | `README.md`, `levelupdiag_manifest.json`, `pyproject.toml` |

The archives support the role and lifecycle distinction, not a current local Git HEAD or independently qualified integration. The [owner consolidation note](https://github.com/Rejean-McCormick/KristalDiag/blob/main/docs/CONSOLIDATION.md) is a navigation link; the captured evidence above is the basis for this update.

## C0 invariants

The 55 canonical repositories, 53-role target baseline, companion and additional repository inventories, frozen graph JSON, historical evidence ledgers and owner version/contract pins are not changed. Navigation is not promoted to a canonical repository or new graph edge. GitSink exclusions and Windows installation are separate operator decisions. No owner source, wiki remote, GitHub commit or publication was changed by this offline update.
