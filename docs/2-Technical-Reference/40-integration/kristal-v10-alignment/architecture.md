<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../../../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../../../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# Kristal v10 — Ownership and navigation architecture

```text
Kristal Framework v10 (contracts, semantic state identity, v9 commitments)
  ├─ Authoring Kit 3.2.4+ → local check/build/read-surface
  ├─ KristalDiag / C1 → independently scoped qualification evidence
  ├─ C2 / GitHub Bootstrap → revocable owner-authorized write & release policy
  ├─ Kristal Manager → local inventory, controlled read-surface sync and derived index
  │     ├─ kristal-public     (hosted read surfaces; C3 gate)
  │     ├─ kristal-private    (historical separately governed collection)
  │     └─ private federated hosts (thematic or single-member; explicit Manager routing, Bootstrap identity)
  ├─ Arketype → non-normative structural design patterns & neutral workspaces
  ├─ Konstellation → My Kristals fleet explorer + in-Kristal Lens/graph navigation
  ├─ Kompiler → authorized read-only Context Packs (provenance/coverage)
  └─ Konstellation Light → optional static public projection from approved releases

kOA Digital Ecosystem/C0: versions + ownership + evidence + unresolved decisions
Kristal-Kollection: historical registry / provenance crosswalk only
```

## Ownership, not a monolith

| Concern | Owning repository / service | Not owned by C0 |
|---|---|---|
| Normative schema, identity, commitments and compatibility | Kristal Framework | Canonical artifacts, decisions to publish |
| Local workspace and v9 build/reader projection | Kristal Authoring Kit | A separate Framework definition |
| Independent qualification | KristalDiag (C1) | C0 documentation or CLI success badges |
| Approval, trust, visibility and network setup | GitHub Bootstrap / C2 (owner policy) | A silent public push |
| Operational inventory, scoped sync/read-surface index | Manager | Semantic interpretation of every domain |
| Hosted collections and C3 integrity | Individual collection hosts; separately scoped C3 evidence | A universal local registry or public authority from private routing |
| Instance navigation and concept exploration | Konstellation | Domain canon, inventory authority or publication |
| Template and visual archetype catalogue | Arketype | Actual instance list or fact qualification |
| Context Pack/read-only reasoning assistance | Kompiler | Build/publish/activate |
| Historical crosswalk and archives | Kristal-Kollection | New v10 collection-index authority |

**Important invariants:** Logical State != materialization; State Commitment != Git SHA; Reference != ownership transfer; read surface != canon; sync != immutable publication != activation; repository visibility != authorization; missing remote file != absence of knowledge.

## Two kinds of navigation

1. **Across Kristals:** Konstellation's proposed *My Kristals* view consumes authorized Manager inventory and verified GitHub index metadata, reconciles by **explicit `state_ref` and exact revision**, and preserves source/visibility/readiness.
2. **Inside a Kristal:** Konstellation uses existing Lens/query/renderer features where the particular state has a supported semantic reader. GitHub v10 manifest topology alone does **not** decode arbitrary polymorphic v9 concepts.

**Proof boundary:** Existing Konstellation v10 tests cover its derived GitHub host topology; they do not prove universal polymorphic semantic reading or a complete 126-local-workspace fleet integration.

## Diagnostic identity and navigation boundary (2026-12-01)

```text
LevelUpDiag-Kristal 0.6.0 (historical conformance harness)
  └─ functional consolidation from v7 → KristalDiag (independent C1 examiner)

kristal-public + Konstellation-Light
  └─ optional read-only observation → LevelUpDiag-Kristal-Navigation (local)
```

These are separate diagnostic roles. Navigation's K20–K23 are suite-specific levels, not KristalDiag conformance levels or a substitute for C1. Local integrity/alignment observations cannot establish C2 authorization, C3 publication or C4 approval. No new mandatory product edge or contract is introduced. See [diagnostic lifecycle and evidence](../../../inventory/KRISTAL_DIAGNOSTICS.md).


## Private host coordination (2026-12-18)

The [dated federation coordination note](../../../integration/KRISTAL_GITHUB_FEDERATION_2026-12-18.md)
records the revised operational topology and evidence boundary. The Manager
routing index is intentionally restricted and is not a second C0 registry.
The historical two-collection topology remains a supported context, not the
only possible private routing model.
