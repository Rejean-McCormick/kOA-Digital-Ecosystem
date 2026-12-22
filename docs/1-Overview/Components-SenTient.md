<!-- koa-sentient-linguistic-20261221:begin -->
> **Cap linguistique — 21 décembre 2026 (cible candidate).** Référence transversale des responsabilités et parcours; registre C0 des dépôts, pas propriétaire d’un moteur linguistique. Consulter [l’intégration et l’état réel](../SENTIENT_LINGUISTIC_INTEGRATION.md) et [les routes de navigation IA](../ai/SENTIENT_LINGUISTIC_NAVIGATION.md) avant toute nouvelle intervention sur ce sujet. Voir aussi [architecture bidirectionnelle commune](../2-Technical-Reference/40-integration/multilingual/SENTIENT_LINGUISTIC_ARCHITECTURE.md). Le rôle optionnel de SenTient pour les sources déjà structurées reste inchangé.
<!-- koa-sentient-linguistic-20261221:end -->

# SenTient

SenTient is an optional **extraction/resolution capability**, not the universal proposal boundary of the ecosystem.

Depending on the Profile it may consume source material, Claim-IR, Kristal State, Exchange fragments or dataset records and may produce Resolved Claim-IR, Kristal State updates, resolution bundles or candidate mappings.

## Constraints

SenTient:

- must preserve provenance and unvaluation;
- must not silently upgrade valuation, validation or recognition;
- must not assign authority recognition;
- must not mutate a Reference Exchange by side effect;
- is optional when a source already emits a supported Kristal-native structured input.

Claim-IR / Resolved Claim-IR remain valid compatibility and extractor profiles under Kristal v6, but kOA documentation must not present them as mandatory for every knowledge flow.
