# Apply the Konstallation XKore C0 update — 29 December 2026

This is a documentary overlay prepared from the supplied kOA Digital Ecosystem snapshot, not an installed Windows or GitHub revision.

## Installation

Apply the overlay to the existing declared C0 checkout:

`C:\mycode\kOA_Digital_Ecosystem\kOA_Digital_Ecosystem`

Review `OVERLAY_XKORE_20261229_MANIFEST.json` against the local base hashes before copying. Back up and merge any conflicting local file instead of overwriting it. Copy only the included repository-relative paths. Do not delete unlisted files, particularly `docs/target/`, or change `.git`. No Git push, remote operation, runtime launch, capture or publication is performed by this update.

## Documented paths

- Application: `C:\mycode\Konstellation\Konstallation-XKore`
- Wiki: `C:\mycode\Konstellation\Konstallation-XKore.wiki`

The operator reports GitHub existence. Candidate identity `Rejean-McCormick/Konstallation-XKore` is derived from the existing namespace and checkout name. Confirm the actual local origin, HEAD, visibility and Wiki remote separately. Both directories are operator-declared, not inspected in this environment.

## Scope

- Existing additional repository registry: one new distinct, non-enrolled XKore entry with associated Wiki (not a separate application).
- 55 canonical roles unchanged; **101 declared historical/current roots, 98 selectable**, including 31 additional identities.
- Existing original Konstellation, Manager, Light and Publisher retained.
- Source-observed ports 4331, 4332, 4333 recorded as not allocated. No change to the proposed C0 port pool.
- Updated derived repository navigator, integration documentation and AI guides. The pinned AGENTS.md and historical evidence remain byte-identical; AI routing uses the updated docs/ai entry points.
- No code capture, publication, contract adoption, private data or qualification authorization.

## Validation

- 38 targeted reconciliation, XKore, port, role and lifecycle tests passed.
- Repository inventory renderer, proposed dev-port registry (21 services/10 blocks), and historical documentation audit (55 digests/17 findings) passed.
- Full test suite after the update has the same 24 error identities as the original supplied snapshot. Missing target/ and Wiki source files block relevant target/guide validation. No new errors or assertion failures. The non-target portion of the navigator was updated from existing inventory and its renderer; the full renderer must be checked on the complete owner checkout.
- Four contract registry digest mismatches predate this overlay; immutable pins and the corresponding files remain unchanged. Do not rewrite them to manufacture a pass.

On the complete checkout, run:

```powershell
python scripts/render_repository_inventory.py --check
python scripts/dev_ports.py validate
python scripts/validate_documentation_audit.py
python scripts/render_ecosystem_guide.py --check
python -m unittest tests.test_konstallation_xkore_inventory
```

Review the [C0 integration note](docs/2-Technical-Reference/40-integration/konstellation/xkore-2026-12-29.md) and [dated source/path observation](docs/inventory/konstallation-xkore-observation-2026-12-29.v1.json). This is not qualification of the XKore application or private Kristal data.
