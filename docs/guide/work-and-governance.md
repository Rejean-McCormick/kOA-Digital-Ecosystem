# Civic collaboration, governed execution and knowledge return

**Scope:** reader guide to FC-07–09, FC-15, FC-18 and FC-24, not a change to the active IK catalogue.

## Decision, work, impact

```mermaid
sequenceDiagram
  participant K as Konnaxion
  participant I as Interaction Kernel
  participant O as Orgo
  K->>I: Authorized finalized DecisionRecord
  I->>O: governance.decision.execute/1.0.0
  O-->>K: Acknowledgement is not terminal success
  Note over O: Owner-governed Cases, Tasks and effects
  O->>I: accountability.impact.publish/1.0.0
  I->>K: Durable reconciled result
```

The [21 September local bilateral qualification](../status/2026-09-21-konnaxion-orgo-ik-e2e-qualification.md) retains its exact scope. It is not a general production certification. The two opposite directions remain current required directions; other IK profiles require separate owner adoption. No Daat intermediary is required for this internal handoff.

| Owner or surface | Responsibility |
|---|---|
| [Konnaxion](https://github.com/Rejean-McCormick/Konnaxion) | Civic consultation, finalized DecisionRecords, collaboration and accountability; Keen Konnect is the stable collaborative core |
| [Konnaxion Worlds](https://github.com/Rejean-McCormick/Konnaxion-Worlds) | Scoped universe/world definitions for civic context; package presence does not prove an active World |
| [Kosmark](../2-Technical-Reference/40-integration/kosmark/README.md) | Local Universe/World catalogue and pack review, manifest composition, observed inventory reconciliation and explicit native DEV load; no publication or qualification authority |
| [Orgo](https://github.com/Rejean-McCormick/Orgo) and [Orgo Worlds](https://github.com/Rejean-McCormick/Orgo-Worlds) | Signals, Cases, Tasks, workflows, organization/tenant state, authorization and durable terminal reconciliation |
| [Interaction Kernel](https://github.com/Rejean-McCormick/Interaction-Kernel) | Versioned envelopes and adopted profiles; no business state |
| [Katalyse](https://github.com/Rejean-McCormick/Katalyse) | Specialized knowledge return workbench for authorized contexts; sends evidence-linked candidates to owner review, not completed decisions |
| [Konductor](https://github.com/Rejean-McCormick/Konductor) | Governed agentic execution proposals and tools, subject to owner policies |
| [Kor](https://github.com/Rejean-McCormick/Kor) | Personal mobile attention, presentation, offline UX and capture from authorized owner Worlds; not a replacement product hierarchy |
| [KeyFlow](https://github.com/Rejean-McCormick/KeyFlow) | Stable declarative multilingual form blueprints and local preview; host admission and effect execution are external gates |

## A return loop without a new central orchestrator

The Katalyse 0.3.0 documentation describes eight specialized Studios and a recursive return of structured, evidence-linked results to Konstruct, Stockage and Kompendio. Kintsugi is the methodology, not a new repository or runtime owner. The stable Keen Konnect core remains intact. The 15 December EkoH candidate closure records intake, return and feedback in FakePlant development lanes, including rejection/replay tests and `changes_requested`; no activated profile or canonical mutation follows. See [coordination and admission](../2-Technical-Reference/40-integration/katalyse/README.md) and [15 December evidence](../integration/EKOH_KATALYSE_CLOTURE_2026-12-15.md).

## Work rehearsal versus execution

[kOA-Workflow](https://github.com/Rejean-McCormick/kOA-Workflow) lets people and assistants design, rehearse and discuss what should happen when roles exchange work. Workflow Studio can model an interruption and its decision dependencies, but it cannot authenticate actors or perform a real Task. [kOA-Wormhole](https://github.com/Rejean-McCormick/kOA-Wormhole) explores where people should go next and how they return. These two prototypes complement the target design; neither replaces Konnaxion, Orgo, Koali Spaces, Konfid or IK. See [workflow and contextual navigation](workflow-and-navigation.md).

## Example: a public works decision

1. A civic group considers a proposal in its World; Konnaxion owns the discussion and final decision.
2. A supported adopted profile transfers the authorized decision to Orgo. Orgo owns the receiving Signal/Case and permitted tasks; a receiver can reject or acknowledge.
3. An operator might rehearse an interruption with Workflow Studio, or find the relevant task in a contextual navigator. A form blueprint may describe evidence input, but the owning service validates every action.
4. Orgo returns terminal work evidence through the agreed boundary; Konnaxion derives its accountability view. If a proposal is reopened, the owner of each record makes the corresponding transition. No UI or assistant infers that a receipt equals a completed effect.

See [FC-07](../target/functional-chains/chains/FC-07-civic-deliberation.md), [FC-08](../target/functional-chains/chains/FC-08-governed-execution.md), [FC-09](../target/functional-chains/chains/FC-09-world-contexts.md), [FC-15](../target/functional-chains/chains/FC-15-agentic-workflows.md), and the [Konnaxion/Orgo integration reference](../2-Technical-Reference/40-integration/orgo-konnaxion/index.md).

## Design before execution

Use [OrKestra](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md) to prepare and rehearse a fictional role or organizational environment, not to finalize civic decisions or execute tasks. The resulting candidate composition can guide human review of an exact owner-native interface. No new IK profile, access grant or execution authority follows from the design.
