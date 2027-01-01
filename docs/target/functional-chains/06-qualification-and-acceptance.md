# 06 — Qualification and acceptance

**Status:** `TARGET_DESIGN`.

Levels: `TARGET_DESIGN`, `SOURCE_OBSERVED`, `OWNER_TESTED`, `CROSS_OWNER_QUALIFIED`, `RELEASE_AUTHORIZED`, `DEPLOYED_OBSERVED`. Never promote a level merely because a code file or CI workflow is present.

Every boundary requires exact revision pins, positive/negative schema fixtures, authorization denial, source integrity checks, changed-intent replay rejection, pending-versus-terminal reconciliation, private/public classification, dependent-service failure and rollback.

A full composed chain is qualified only when all its required producer/consumer pairs pass together on the selected environment/profile. The 53 snapshot hashes only prove offline bytes were captured.

## Accessibility acceptance for blind users

For each supported user journey, the responsible owner verifies the [essential accessibility layer](10-quality-attributes.md) with a keyboard and screen reader, without a pointer or visual cues. Run automated checks on key views and repeat the following manual checks for the applicable features.

| Task | Pass condition |
|---|---|
| Open a view and navigate to an action | The user can identify the current view, find the main content and reach every available action in a predictable order. |
| Explore a diagram or a long list | The user can search, inspect an item and follow its relationships. Loading more items preserves the current position. |
| Submit a form with an invalid field | The reader identifies the field, explains the correction and lets the user resubmit without re-entering valid data. |
| Review and cancel a consequential action | The user can identify the target and effect, cancel without changing state and resume at the initiating control. |
| Confirm an action and wait for completion | The reader distinguishes pending, successful and failed outcomes. A failure explains the next available step. |
| Change products, switch language or open an offline copy | The user can identify the new context, read the content in its declared language and continue the supported task. |
| Attempt to open restricted content | The user receives an understandable denial. Accessible labels, descriptions and announcements disclose no restricted content. |

Record the product revision, journey, environment, locale, assistive technology and version, expected outcome and observed result. For composed journeys, include the participating revisions and test the complete route. A failed applicable check blocks accessibility acceptance for that journey until a successful retest.

[Functional chain index](README.md) · [Repository coverage](05-repository-coverage.md) · [Acceptance](06-qualification-and-acceptance.md)
