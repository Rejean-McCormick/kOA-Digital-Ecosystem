# kOA — patrimoine lexical existant et plan de complément (23 décembre 2026)

**Actualisation de navigation, non normative.** C0 reste l'autorité des identités et racines de dépôts. Les contrats propriétaires, profils et pins priment; aucune admission, mutation ou activation. Voir [architecture bidirectionnelle](SENTIENT_LINGUISTIC_ARCHITECTURE.md) et [routes existantes](SENTIENT_LINGUISTIC_ROUTES.md).

## Point d'entrée unique du patrimoine

Dans le dépôt C0 Rejean-McCormick/diK (résoudre via docs/inventory/repositories.json) :

- docs/ai/RESSOURCES_LEXICALES_LOCALISATION_ET_USAGE.md : accès natifs, modèles d'identité, procédures de localisation, preuves et limites.
- docs/inventory/RESSOURCES_LEXICALES_LOCALES_2026-12-23.v1.json : registre **documentaire daté** des chemins, profils, schémas, sources d'évidence et compteurs, non un nouveau C0 ou config runtime.
- docs/PROPOSITION_COMPLEMENT_INDEX_INVERSE_V6.md : contrat candidat de consultation fédérée et sidecar V6 conditionnel, priorités et gates. Pas un build livré.

R4/R5/R6/R7.1 et V5.24.4 sont présents physiquement. R4 : 1 675 319 lexèmes, 17 671 353 formes; R6 : 631 861 lignes de surfaces distinctes; R7 : 4 342 événements privés. V6 : 82 codes, 83 SQLite, 121 780 373 Q/P sur le snapshot 2026-09-22, 637 codes de réserve. Les 82 SQLite V6 sont directes Q/P→payload; l'inverse global reste à établir **après** réutilisation des index existants. Skope name.idx_name_norm est confirmé par schéma; la route stricte avec témoins/locale/troncature reste à qualifier. Le Compact fr/en/mul ne représente pas l'inverse de toutes les 82 bases. Ne pas additionner ces ressources comme données uniques.

## Propriétaires et guides à lire

| Dépôt (résoudre par C0) | Route documentaire complémentaire | Frontière |
|---|---|---|
| diK | docs/ai/RESSOURCES_LEXICALES_LOCALISATION_ET_USAGE.md + proposition | propriétaire lexical et fédération de consultation |
| SenTient | Docs/ai/REPRISE_PATRIMOINE_LEXICAL_2026-12-23.md | texte→interprétation candidate; consomme les routes propriétaires |
| Skope | docs/ai/REPRISE_PATRIMOINE_LEXICAL_2026-12-23.md | noms/alias externes, contexte agrégé, preuve brute par lecteur propriétaire |
| EncyKlopedia | même chemin | sources et index; Harvester différé WAL; documentaire distinct |
| SemantiK-Architect | même chemin | connaissance→langage, communication/PGF/diK |
| Kristal-Authoring-Kit | même chemin | contrôles natifs de structure et identités, aucune admission automatique |
| Kristalizer | même chemin | rapprochement, preuves et build privé selon autorisation |

GF_Wordbench, GF_RGL_AI_Compendium, GF_Observatory, Ars-Magna-Defluens : lire les guides d'intégration du 21 décembre et la référence externe **sans modifier ces checkouts tiers**. SenTient-Next est un espace de travail local sous SenTient-Research rapporté par le propriétaire, pas un nouveau C0 ni une origine Git présumée. Sa navigation locale doit pointer vers le guide SenTient; n'y publier rien.

## Plan

1. Récupérer la preuve Pack27.1 et confirmer les routes existantes (Pack27 initial suspendu, aucune exécution Pack27.1 attestée par ce lot).
2. diK : faire évoluer/reconnecter les accès propriétaires pour une consultation fédérée traçable. Skope : exposer les témoins langue/nom/alias et coupure via son index existant; pas de scan de entity.label_fr/en, pas de seconde ingestion.
3. SenTient : consommer les candidats et qualifier la morphosyntaxe, les rôles, l'ambiguïté, les relations et l'ancrage natif; Kit/Framework et Kristalizer contrôlent les admissions et la construction, SemantiK/GF réalisent et permettent la relecture. Pas de RAG/LLM obligatoire dans le profil symbolique.
4. Seulement si manque réel confirmé : proposer la projection inverse V6 pour les codes nécessaires, dérivée des shards, indépendante, sans modifier sources ni recopier compact. Pilote mesuré et autorisation explicite avant extension; distinguer les 82 codes compilés des 637 en réserve.
5. Revue Git: modifications documentaires séparées et vérifiées, pas de push, pas de nouvelles bases/dumps/sauvegardes/journaux de décision dans GitHub. Les données privées et droits demeurent séparés.

Ne pas promouvoir une preuve de présence de schéma en preuve de fonctionnement intégré. Les résultats de la passation locale 23/12 signalent des travaux GF et SenTient privés bornés; l'intégration complète sur nouveaux textes reste à qualifier. Les contrats propriétaires et les états historiques restent conservés.
