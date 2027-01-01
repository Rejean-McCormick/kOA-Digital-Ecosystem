# Workflow design, contextual navigation and human continuity

**Status:** additional owner projects registered on 21 December 2026. This reader guide distinguishes design and offline rehearsal from adopted product contracts, runtime authorization and effects.

## A different question for each tool

| Tool | Question it answers | What remains elsewhere |
|---|---|---|
| [kOA-Workflow](https://github.com/Rejean-McCormick/kOA-Workflow) / [Wiki](https://github.com/Rejean-McCormick/kOA-Workflow/wiki) | How should roles exchange a work item, evidence and decisions; what happens when the route is interrupted? | Authentication, real task formation and execution are owner-controlled |
| [kOA-Wormhole](https://github.com/Rejean-McCormick/kOA-Wormhole) / [Wiki](https://github.com/Rejean-McCormick/kOA-Wormhole/wiki) | Where should the next person land, and can they return to an authorized context without losing local work? | Availability, route binding, rights and mutations require owner-side resolution |
| [OrKestra](../2-Technical-Reference/40-integration/orkestra/README.md) | How can versioned role/environment recipes and capability references form a scoped candidate assembly? | Owner runtime, permission, native handoff and release remain separate |
| [Koali Spaces](https://github.com/Rejean-McCormick/Koali-Spaces) | How can admitted product surfaces be composed in an optional host? | Products retain their UI/business state and operation authority |
| [Kor](https://github.com/Rejean-McCormick/Kor) | How does a person handle authorized World-based work, attention and capture on a phone? | Civic and operational state remains Konnaxion/Orgo-owned |
| [Koali Scenario Mosaic](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic) | What recognizable sociotechnical situations illustrate possible shared responses? | Editorial scenario and candidate World definitions are not active deployments |

The Workflow Codex and offline Studio are design/training tools. The supplied README reports 100 roles in ten sectors, with 595 base decisions and 100 optional interruption checkpoints; its 14 guided workshops contain 170 decisions and 448 condition combinations. These are scenarios and simulations, not 100 configured operational workflows or 448 live executions.

Wormhole v2 is a bilingual offline navigation prototype. It provides a catalogue, destination search, role-masking pilots and a local return mechanism. Candidate task and work-area mappings require product-owned binding. The 21 December observation recorded the embedded **1.1.0** Studio artifact. The separate Workflow archive reported **1.2.1**, and Workflow GitHub main reported **1.1.0** on that date. The [30 December local profile](../status/current.md#local-ecosystem-evidence--30-december-2026) delivered the corrected **Studio 500 R2** in Wormhole. Keep the embedded and standalone owner artifacts attached to their tested versions.

[Dated repository and snapshot observation](../inventory/workflow-wormhole-repository-observations-2026-12-21.v1.json) contains the independently checked GitHub URLs, observed versions and digest comparisons, with local Git origins and whole-repository equivalence still unknown.

## Verify the local navigation routes

1. **Koali → Wormhole → embedded Studio.** Use the [Koali owner launcher](evidence-and-operations.md#start-and-check-the-local-ecosystem) and the existing Wormhole Windows pack. From the pack, `./Install.ps1 -Mode Start` starts its local HTTP service with PowerShell 7.2+. Open Wormhole from `/ecosystem` and select `W031/D06`. Confirm D06 and its prerequisite approval. The kOA-Diag intermediate and deep plans can compare the installed HTML fingerprint with the Wormhole checkout. Opening `kOA-Wormhole-v2.html` directly covers the standalone artifact path.
2. **OrKestra → standalone Workflow Studio.** Use the [OrKestra owner launcher](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md). From **Related workflows**, open `W071/D03` and confirm D03 in `kOA-Workflow-Studio.html#W071/D03/orkestra` and the **Return to OrKestra** instructions. The owner Chromium smoke test covers this route and return prompt.

Follow the active owner README for test commands and dependencies. Record the exact artifact, mode and observed decision. An autonomous browser run, the installed HTTP fingerprint and the complete route from Koali provide different evidence. [kOA-Diag companion guide](../inventory/KOADIAG_OPERATIONS.md)

## Reference scenario: an interrupted municipal workflow

In a fictional Maple Street exercise a role is reviewing a work item, but a necessary approval or source is missing. Workflow Studio can rehearse which checkpoint must wait and which independent branches remain usable. Wormhole can present candidate destinations, model the switch to another authorized context, and offer a return to the prior draft. A real implementation would require all of the following:

- A stable destination identity, including product owner, World/pack/object and relevant revision, not a free-text title alone.
- Filtering before indexing or ranking sensitive suggestions, rechecking visibility before reading and returning; role masking is presentation, not authorization.
- Fresh owner-side route, object, operation and permissions resolution. An unavailable or unauthorized target fails closed.
- Scope-bound local draft state and history; no leakage across people, tenants, products or contexts. A navigation action does not complete the task.
- Exact handoff/return evidence and error handling for admitted routes; no new C0 registry, no duplicated authoring or operational state.

For real work, Konnaxion and Orgo continue to own decisions and effects; a destination product may run standalone. This design guide adds no mandatory orchestration, new IK profile or active connector.

## Where it belongs in the formal architecture

- [FC-08 governed execution](../target/functional-chains/chains/FC-08-governed-execution.md) — Workflow is explanatory rehearsal, not an execution owner.
- [FC-09 World contexts](../target/functional-chains/chains/FC-09-world-contexts.md) — navigation retains universe/world identity, not access by label.
- [FC-14 identity and policy](../target/functional-chains/chains/FC-14-identity-and-policy.md) — owner checks at destination.
- [FC-15 agentic workflows](../target/functional-chains/chains/FC-15-agentic-workflows.md) — a design proposal is reviewed before authorized execution.
- [FC-17 composition](../target/functional-chains/chains/FC-17-application-composition.md) — optional host and owner-native interfaces.
- [FC-24 operations and recovery](../target/functional-chains/chains/FC-24-operations-and-recovery.md) — return is distinct from durable business reconciliation.

These are reading cross-references, not additions to the formal 24-chain/55-role register or accepted integrations. See [governed work](work-and-governance.md) and [experience and platform](experience-and-platform.md).

## Design-time assembly before an owner handoff (2026-12-25)

OrKestra composes independent fictional contexts with pinned recipe and binding references before owner authorization. It must not replace Workflow Codex or Kontexte frames, Wormhole, Koali host, Orgo execution, Konductor missions or Kristal authority. Its local v0.3 campaign and staged v0.4 successor review are not adopted native operations. [Composition boundary](../2-Technical-Reference/40-integration/orkestra/README.md).

## Start with a reusable OrKestra blueprint

[OrKestra](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md) provides a versioned library of fictional role and environment recipes. Search by role or context, inspect exact owner references and preview or compare a scoped composition before using native tools. OrKestra plans are not Workflow Codex decisions, Orgo tasks, Konductor missions or admitted Wormhole routes. Keep actual execution, identity and navigation with their owners.

## Open the original role decision from OrKestra

[OrKestra and Workflow Studio](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md) share the W role design references. With the optional tested launcher v3 installed, select a model, choose **Related workflows**, inspect the source M pattern and D decision, then **Open in Workflow Studio**. Studio retains its existing graph and local rehearsal. **Return to OrKestra** explains application switching. Only W/D identifiers cross in the local fragment; no plan, private state, grant or native workflow is transferred. This is not a Wormhole route adoption or a production connection.
