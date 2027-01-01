# 10 — Quality requirements

**Status:** `TARGET_DESIGN`.

Target properties: integrity, reproducible builds and imports, versioned compatibility, least-privilege identity, actual PEP enforcement, protected student/clinical data, idempotent processing, explicit fallback locale, accessible bilingual navigation, offline/local-first where promised, measured degraded state, independent diagnostics and owner-controlled rollback.

Set concrete numerical SLOs only after owners select an environment and measurement basis. Keep publication/custody rights and operator privileges disjoint.

## Essential accessibility layer for blind users

**Decision** — `USER_DECIDED`. Accessibility is a core requirement of every kOA user interface and human-readable deliverable, including local and offline views. The following requirements define the target experience. Web surfaces target WCAG 2.2 Level AA.

- **Orientation.** Give each view a descriptive title, a logical reading order, headings and named regions. Expose the language of the content and any change of language so assistive technology can pronounce it correctly.
- **Navigation.** Make every permitted action reachable and operable by keyboard. Keep focus predictable and visible. When a dialog closes, return focus to its opener or the nearest meaningful control. When a user changes products, identify the destination and place focus at a useful starting point.
- **Controls and forms.** Expose each control's name, role, value and current state to assistive technology. Associate instructions and errors with the relevant fields. Explain how to correct invalid input and preserve valid entries.
- **Content and relationships.** Provide text descriptions for meaningful images, headers for data tables and a navigable equivalent for diagrams, maps and graphs. A user must be able to find an item, inspect its relationships and follow a link without seeing the layout. Preserve these relationships in exported documents.
- **Feedback and decisions.** Communicate progress, errors, confirmations and final outcomes through accessible text. Announce updates without interrupting the user's position. Before a consequential action, make its target and effect clear and offer the same confirmation and cancellation choices.
- **Privacy and continuity.** Apply the same access rules to descriptions, alternate views and announcements as to the underlying content. Preserve accessible names, reading order and state when a shared interface embeds a product or an offline reader opens a package.

Each product owner implements and verifies the requirements for its surfaces. The owner of a composed journey verifies the handoffs with the participating products. See [qualification and acceptance](06-qualification-and-acceptance.md).

### Shared web navigation

The Facet accessibility adapter provides a main content shortcut and a French or English page explorer. Press Tab from the start of the page to reach these controls. Search by name or filter by heading, region, link, action, field or embedded application. Choosing a result moves focus to the original control. The user decides whether to activate it. Escape closes the explorer and returns focus to its opener.

Each document provides its own navigation, including inside embedded applications. Owners supply the names, states, descriptions and alternatives for their content. Native applications use their platform's accessibility services. The same acceptance criteria apply to both.

[Functional chain index](README.md) · [Repository coverage](05-repository-coverage.md) · [Acceptance](06-qualification-and-acceptance.md)
