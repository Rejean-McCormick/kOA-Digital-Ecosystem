# Experience, identity, platform and lifecycle

**Scope:** FC-14, FC-16–17, FC-19, FC-22 and FC-24. An application can remain standalone. A shared shell is not a shared business database or implicit authority escalation.

## Layers and owners

| Layer | Selected owner or source | Boundary |
|---|---|---|
| Human-facing composition | [Koali Spaces](https://github.com/Rejean-McCormick/Koali-Spaces) | Optional host, Space definitions, manifests and routes; owner-controlled UI and business actions |
| Presentation design authority | [kOA UI Design Definition / Facet](https://github.com/Rejean-McCormick/kOA-UI_Design-Definition) | Shared design language and registered profiles; no business state or permission authority |
| Mobile experience and contextual navigation | Kor and kOA-Wormhole | Derived suggestions, attention or route proposals; each destination checks current access |
| Policy and identity | [Konfid](https://github.com/Rejean-McCormick/Konfid) and admitted identity providers/profiles | Identity proof, scoped permissions and owner business authorization are different |
| Platform profiles and lifecycle | [kOA-Linux-Koali](https://github.com/Rejean-McCormick/kOA-Linux-Koali), [Koali Control Panel](https://github.com/Rejean-McCormick/Koali-Control-Panel) | Profile selection, trust, release admission, host lifecycle; not semantic or civic state |
| Capsule deployment and testing | [Konnaxion Capsule Manager](https://github.com/Rejean-McCormick/Konnaxion-Capsule-Manager), product/node owners and examiners | Exact authorized host transition and scoped evidence; test proofs are not VPS deployment |
| Portable packages and read/release tooling | [Kontainer](https://github.com/Rejean-McCormick/Kontainer), Kristal runtime owners, [Konstellation Publisher](https://github.com/Rejean-McCormick/Konstellation-Publisher) | Build/package, independent qualification, publication and activation remain separate |
| Public-facing orientation | [Homepage](https://github.com/Rejean-McCormick/HomePage-initkoa.org), [initkoa-docs](https://github.com/Rejean-McCormick/initkoa-docs), [Koali Scenario Mosaic](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic) | Approved public metadata and editorial views; never private operational or restricted source routing |

## The common presentation language

Facet visual 0.8.0 is selected. The [C0 design authority note](../inventory/FACET_DESIGN_AUTHORITY.md) identifies integration package 0.9.1 and source-reviewed frontend cohorts. It does not certify consumer deployment, Kin City companion mapping, or Pages publication. Koali Spaces' documented Surface Layer 1.1 / implementation hardening 1.2 stays a distinct owner contract. A profile may supply common appearance and technology conventions while its owning application maintains accessibility, permissions and error handling.

The current Mosaic documentary export describes 13 bilingual Worlds and historical 36-card scenarios. These support recognizable walkthroughs, not proof that 13 Worlds are activated. Application composition and public editorial stories should link to the correct context, not claim live effects.

## Using the accessibility layer

Press Tab from the start of a web page for the main content shortcut. Press Tab again for **Explore page**. Look up a heading or an action, then select it to move focus. Escape restores the opener. In an embedded product, use that document’s own explorer. Médiathèque offers a text list in the catalogue. Kor uses Android accessibility controls.

The local checks on 31 December 2026 covered 16 web screens. Each exposed the explorer and search field, returned focus on Escape and supported the shortcut to main content. The checks also included the empty Médiathèque home page and the Kor opening screen on an emulator. See the [target requirements](../target/functional-chains/10-quality-attributes.md) and [acceptance criteria](../target/functional-chains/06-qualification-and-acceptance.md). Assistive device testing and authenticated journeys remain separate.

## Release and activation

```mermaid
flowchart LR
  B["Owner build"] --> Q["Exact-input qualification"]
  Q --> A["Explicit owner authorization"]
  A --> R["Immutable release / admission"]
  R --> H["Selected host activation"]
  H --> O["Health and receipts"]
  O -->|failure| Rollback["Owner rollback / recovery"]
```

Space activation, Kristal RuntimePack activation, linguistic RuntimeSet activation, a public Pages build and a product release are separate lifecycles. The first-priority tandem profile (Linux VPS / Docker / Capsule Agent) is a scoped operator decision; the historical synthetic and local tests do not prove an operational VPS. The [C0 tandem reference](../2-Technical-Reference/40-integration/tandem-vps-capsule-agent/README.md) describes gates.

The Publisher's captured README describes 0.2.0-alpha.2 transactional simulation **without live remote deployment**. Do not rely on an older live remote pathway. Local development ports are [proposed allocations](../../config/local-dev-ports.v1.json), not detected listeners or OS reservations; owner adoption and confirmation remain separate.

See [target interfaces](../target/BOUNDARIES.md), [reference deployment profiles](../target/functional-chains/09-reference-deployment-profiles.md), [quality attributes](../target/functional-chains/10-quality-attributes.md) and [the Wiki publication procedure](../wiki/README.md).
