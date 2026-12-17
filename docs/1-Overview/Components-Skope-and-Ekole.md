# Skope, Ekole and Iconik — application ownership

**Status: owner-snapshot reconciliation / proposal; no claim of production integration.**

## Skope

- **Owner:** Skope repository (generic repository `Skope`).
- **Role:** visually scopes a Wikidata-derived working skeleton for a future Kristal, preserving QIDs/PIDs and source assertions.
- **Capabilities evidenced:** local Python/SQLite index from supported Wikibase JSON formats, per-branch depth controls, directional/property filters, external convergence candidates with explicit acceptance, offline preview, reproducible *prototype* ZIP export.
- **Does not own:** EncyKlopedia's acquisition authority, Daat mapping/ACL, Kristal canonical identity/validation, UCKK pedagogical decisions, publishing.
- **State:** operational local prototype with synthetic fixture; the user clone `D:` format and end-to-end v9/v10 qualification are **not established**.

## Kristal Iroquoiens — independent working model

- **Owner:** `Kristal-Iroquoiens-Working`, separate from Skope.
- **Owns:** editorial seed `Q110654499`, recipes, source archives, axes, candidate mappings, cultural review rules and separate working/canon areas.
- **Relationship:** invokes Skope with `--db` and an external `--recipe`. No Skope code is copied and the generic UI is not coupled to the Iroquoian project root.
- **Status:** non-canonical project; synthetic demonstration; extraction from the user’s `D:` clone is not established.

## Ekole

| Repository | Ownership in the November 12 snapshots |
| --- | --- |
| [Ekole](https://github.com/Rejean-McCormick/Ekole) | Curriculum-neutral engine, pack loader, learner portal and teacher editor. |
| [Ekole-Quebec](https://github.com/Rejean-McCormick/Ekole-Quebec) | Québec primary-school corpus with 202 candidate courses, six pathways and its own Kristal authoring sources. |
| [Ekole-Pastorale](https://github.com/Rejean-McCormick/Ekole-Pastorale) | Independent Catholic pastoral corpus with 32 prototype courses and seven pathways. |

Both content repositories provide their own `pack.json` using `ekole.content-pack/0.1`. Install them beside the `ekole` checkout and use the launcher of the desired pack. The [FC-11 design](../target/functional-chains/chains/FC-11-learning-delivery.md) describes the owner boundary. Editorial review and institutional or Moodle qualification remain open.

## Iconik

[Iconik](https://github.com/Rejean-McCormick/Iconik) is an independent visual asset studio, not an Ekole-only application. Its local v0.2 workflow supports concept catalogs, editable compositions, image import, Replicate FLUX.2 generation, version review, approval and WebP export. Konstellation Light and Full share an approved sidecar; Ekole has specialized workflows, while Encyk currently has a generic export adapter. Receiving owners decide whether to adopt assets. See the [Iconik integration boundary](../2-Technical-Reference/40-integration/iconik/index.md).

## Local coexistence

| Service | Default | Notes |
| --- | --- | --- |
| Ekole Québec learner portal | `127.0.0.1:8765` | Portal `/`, learner `/eleve/` |
| Ekole Québec teacher editor | `127.0.0.1:8766` | Started by the Québec pack launcher |
| Ékole OpsConsole | `127.0.0.1:8766` | Alternative/admin launch; **collides with Enseignant** when both use defaults |
| Ekole Pastorale learner portal and teacher editor | `127.0.0.1:8775` / `127.0.0.1:8776` | Started by the pastoral pack launcher |
| Iconik | `127.0.0.1` (dynamic port) | Standalone local server; not a registered service |
| Skope | `127.0.0.1:8767` | Default in accompanying updated Skope repo; overridable |

The port convention is local documentation, **not** an OIDC/Koali/IK service registration or an assertion that every Ékole interface can run concurrently. The historical OpsConsole default overlaps the Québec teacher editor port.

See [contracts & evidence](../2-Technical-Reference/40-integration/skope-ekole/index.md) and [app inventory](../inventory/apps-skope-ekole.json).

## Kamel and Inkuisite — additional applications (2026-12-08)

Kamel is an independent modular card/deck composition system, not merely a visual asset generator. Ekole is a candidate consumer of reviewed Kamel material; no adopted pack or runtime contract is established. Inkuisite is the Ekole-first independent competency examination engine with future UCKK and standalone profiles. Ekole retains learning and curriculum authority. CertifiKation is the intended connected multisource results registry, not an exclusive examination provider. See the [C0 coordination supplement](../2-Technical-Reference/40-integration/kamel-inkuisite/README.md).

## Khorus and Inkuisite — 2026-12-16

Khorus remains a standalone local vocal studio; Ekole learning use is a proposed boundary only. Inkuisite 0.1.0 implements exam assembly, grading, review and local results. Its supplied Ekole import contains 202 banks / 2,183 draft items, with no automatic approvals. Neither Khorus practice measures nor Inkui results imply automatic mastery. See [owner reconciliation and gates](../2-Technical-Reference/40-integration/kor-khorus-inkuisite/README.md).
