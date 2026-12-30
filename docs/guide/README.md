# kOA Digital Ecosystem — navigation guide

**Reader edition: 21 December 2026.** kOA is a federated family of tools for knowledge, civic collaboration, governed work, education, multilingual communication and context-aware access. C0 explains how those tools fit together; it does not own their data, rights, contracts or deployment.

The [final-system specification](../target/README.md) defines the intended system. This guide is a task-oriented reading layer. The [maturity map](../status/current.md) records observed operation and qualification by profile. The [repository navigator](portfolio.md) is derived from the C0 inventory.

## Choose what you want to accomplish

| I want to… | Start here | Owner boundary that matters |
|---|---|---|
| Start Koali and verify the linked profile | [Local startup and diagnostics](evidence-and-operations.md#start-and-check-the-local-ecosystem) | Koali assembles the profile and each product owns its readiness probes |
| Work across repositories with an AI agent | [kOA AI operations manual](../ai/OPERATIONS.md) | Find the owners, choose a scoped check and record what was verified |
| Find, preserve, interpret and share knowledge | [Knowledge and language](knowledge-and-language.md) | Source custody, semantic identity, lexical realization, authorization and read views are separate |
| Discuss a public problem, decide and carry out work | [Governance and governed work](work-and-governance.md) | Konnaxion owns civic decisions; Orgo owns execution |
| Inspect or prepare Konnaxion Universe and World packs | [Kosmark](../2-Technical-Reference/40-integration/kosmark/README.md) | Catalogue YAML and explicit native DEV load; qualification and publication separate |
| Discover, reuse and compose role/environment recipes | [OrKestra — practical use and owner Wiki](../2-Technical-Reference/40-integration/orkestra/USE-AND-DOCUMENTATION.md) | Local design plans, not native execution; use owner-native interfaces only with their own gates |
| Design a way of working or navigate between applications | [Workflow and contextual navigation](workflow-and-navigation.md) | Simulators/designs, route hints and presentation never grant operational authority |
| Teach, learn, assess or explore a specialized domain | [Learning, creativity and domain applications](learning-and-domains.md) | Learning state, source results, content packs, assets and domain records have distinct owners |
| Connect, host or present products | [Experience, identity and platform](experience-and-platform.md) | Product permissions and state survive presentation composition |
| Inspect a repository, investigate a defect or prepare evidence | [Evidence, diagnostics and operations](evidence-and-operations.md) | Observation, independent qualification and publication are different |
| Find a repository or its documentation | [Repository navigator](portfolio.md) and [inventory](../inventory/README.md) | Registration is descriptive, not product admission or Git permission |

## Architecture in one view

```mermaid
flowchart LR
  Source["Research & source custody"] --> Knowledge["Semantic authoring & lexical reference"]
  Knowledge --> Read["Authorized knowledge read surfaces"]
  Knowledge --> Language["Language realization & editorial publication"]
  Civic["Civic deliberation / decision"] --> Work["Governed cases and tasks"]
  Work -->|reconciled impact| Civic
  Read --> Learn["Learning and domain applications"]
  Work --> Context["Contextual access and composition"]
  Read --> Context
  Learn --> Context
  Platform["Identity / platform / release gates"] -.-> Context
  Evidence["Diagnostics & evidence"] -.-> Platform
```

Arrows express *possible owner-governed flows*, not active connectors, deployment or transfer of authority. Consult the [26 target interfaces](../target/BOUNDARIES.md) and the exact bilateral owner contracts before implementation. Daat is the external interoperability boundary; as declared on 12 December 2026 it has no active connection.

## Distinct inventory and evidence perimeters

- **Target architecture:** 55 repository roles, 24 functional chains and 26 target interfaces. The [formal portfolio](../target/PORTFOLIO.md) and [chain coverage](../target/functional-chains/05-repository-coverage.md) retain this normative *design* scope.
- **Declared discovery inventory:** see the [generated repository navigator](portfolio.md) for the current declared and selectable counts. Wiki clones are associated documentary sources. The [21 December reconciliation](current-landscape.md) preserves that day's 99-root scope.
- **GitHub identity observation:** the 21 December reconciliation covered 115 public repositories in the owner namespace, including three archived and 11 additional remote-only identities. [Dated reconciliation](../inventory/github-owner-reconciliation-2026-12-21.v1.json).
- **Observed documentary export:** 98 selected catalogue projects, 39 wikis and 7,657 manifest-listed files, not all code checkouts. The export is PARTIAL; its exact coverage and limits are in the [dated evidence view](current-landscape.md).

## Three rules for humans and AI assistants

1. Start with the relevant owner and current native entry point, rather than reinventing its engine, registry or workflow in C0.
2. Identify the exact artifact, version, rights, authority, dependencies, and expected evidence. An observed file, a local test and an admitted production integration are not interchangeable.
3. When a route, contract, host, reference, or approval cannot be resolved, stop or use an authorized read-only/native path. Preserve the operator's work and the user's context; do not invent an effect, grant, deployment or qualification.

For a comprehensive technical reading sequence use [the final-system specification](../target/README.md), [the 24 functional chains](../target/functional-chains/README.md), [the architecture and boundaries](../target/architecture.md) and [the current maturity map](../status/current.md). Older Wiki pages and frozen contracts remain useful when their dates and scopes are understood.

## Latest additional reader — 29 December 2026

[Konstallation XKore](../2-Technical-Reference/40-integration/konstellation/xkore-2026-12-29.md) is registered as a separate additional, non-enrolled reader. Its [dated observation](../inventory/konstallation-xkore-observation-2026-12-29.v1.json) records operator-declared application and Wiki roots, not verified remote identity or qualification. See the [current repository navigator](portfolio.md) for declared counts; the 21 December observations remain historical.
