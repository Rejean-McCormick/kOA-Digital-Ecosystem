<!-- koa-lexical-patrimony-20261223:begin -->
> **Actualisation linguistique — 23 décembre 2026.** Le patrimoine lexical est désormais inventorié avec sources datées, chemins et accès existants. C0 reste autorité de localisation des dépôts; la feuille de route distingue l’existant du complément proposé. Lire [le guide du patrimoine lexical et des compléments](2-Technical-Reference/40-integration/multilingual/RESSOURCES_LEXICALES_ET_COMPLEMENT_2026-12-23.md) avant ce chantier. Les contrats propriétaires, verrous, pins et décisions explicites restent prioritaires. Aucun build, test terrain, admission, activation ou publication n’est déclenché par cette note.
<!-- koa-lexical-patrimony-20261223:end -->

# kOA-Digital-Ecosystem — intégration du système linguistique kOA

**Statut : orientation candidate de reprise, 21 décembre 2026.** Cette page complète les documents existants; elle ne remplace ni les contrats propriétaires, ni les pins, ni les preuves et états historiques. Aucun nouveau runtime, contrat wire ou admission livré ici.

## Responsabilité

Référence transversale des responsabilités et parcours; registre C0 des dépôts, pas propriétaire d’un moteur linguistique.

## État documenté

L’architecture multilingue de novembre et les fiches SenTient décrivent surtout réconciliation/extraction. Nouvelle cible proposée, sans modification des contrats normatifs.

## Travaux et frontière de consommation

Documenter la double direction et les sources : diK est autorité lexicale, Skope accès structuré, EncyK sources textuelles/lexicales, GF et WordBench grammaire/qualification, SenTient compréhension et composition, Kristalizer propositions et Kit/Framework admission, SemantiK planification et réalisation. Les programmes de publication et orchestration ne sont pas des autorités de sens. Le registre C0 demeure source des identifiants de dépôts et racines; ne pas inventer de nouveau registre. Lier le guide central et les guides propriétaires. État et cible séparés, pas de redéfinition de Claim-IR obligatoire ni de modification historique v5/v6/v11. Les 8 dépôts secondaires restent en attente selon besoin prouvé: Framework, Kit, Integration-Pack, Runtime Orchestrator, Phrase Ops Console, GF Albanian, GF audit, Spek.

## Invariants de reprise

- **Cap :** texte → interprétation sémantique candidate (SenTient) → validation par les propriétaires → Kristal → plan et réalisation (SemantiK Architect / GF). Le parcours direct Skope/Kristalizer et les voies EncyK assistées par IA restent distincts et valables. SenTient est facultatif pour une source déjà structurée.
- **Profil strict candidat :** aucune inférence par modèle entraîné à l'exécution (pas de LLM, embeddings, classifieur neuronal, classement appris). Ressources externes produites par des méthodes statistiques : observations avec provenance et politique explicite, jamais vérité ni sélection implicite; leur admission reste à décider. IA de développement et moteur d'exécution sont distincts.
- Une forme, un lexème, un sens, une fonction GF, un synset/ILI et un Q/P sont des identités distinctes. KQ/KP exige son namespace et le contrat autorisé; l'espace projeté `wikidata` ne crée aucune équivalence dans un autre namespace. KA/KS et valeurs demeurent sous autorité Framework/producteur. Aucun rapprochement par chiffres, similarité, score ou traduction seul.
- Ne pas masquer ambiguïtés, absence, recherche tronquée, déclarations non vérifiées, fallback affichage, modalité, négation, temporalité ou provenance. Un repli anglais de diK n'est pas une traduction grammaticale de la langue demandée.
- Réutiliser ressources et reçus existants. Ni appel réseau implicite, ni recompilation globale de diK, ni nouveau dump, ni activation RuntimeSet, ni écriture canonique, ni publication/push. Une action autorisée suit les contrats et tests du propriétaire.
- Ne jamais annoncer une capacité opérationnelle ou une certification depuis un plan, une fixture ou une sélection de langues. Conserver les anciens contrats, preuves, historiques et versions dans leur périmètre; toute évolution incompatible nécessite une décision du propriétaire.

## Consulter les autorités

- Vue d'ensemble : `kOA-Digital-Ecosystem : docs/2-Technical-Reference/40-integration/multilingual/SENTIENT_LINGUISTIC_ARCHITECTURE.md` (résoudre le dépôt via C0; ne pas supposer un chemin Git/branche).
- Navigation IA locale : [guide de reprise IA](ai/SENTIENT_LINGUISTIC_NAVIGATION.md).
- Dépôts partenaires : SenTient, diK, SemantiK-Architect, GF_Wordbench, EncyKlopedia, Ars-Magna-Defluens, GF_Observatory, GF_RGL_AI_Compendium, Skope, Kristalizer. Leurs guides `docs/SENTIENT_LINGUISTIC_INTEGRATION.md` (`Docs/` pour SenTient) décrivent leur propre frontière.

### Sources locales (documents existants, contrats propriétaires conservés)

- [docs/1-Overview/Components.md](1-Overview/Components.md)
- [docs/1-Overview/Components-SenTient.md](1-Overview/Components-SenTient.md)
- [docs/2-Technical-Reference/20-nodes/tiferet-sentient.md](2-Technical-Reference/20-nodes/tiferet-sentient.md)
- [docs/2-Technical-Reference/40-integration/multilingual/ARCHITECTURE_MULTILINGUE_REFERENCE.md](2-Technical-Reference/40-integration/multilingual/ARCHITECTURE_MULTILINGUE_REFERENCE.md)
- [docs/2-Technical-Reference/40-integration/multilingual/RESPONSABILITES_DEPOTS_DIK_V6.md](2-Technical-Reference/40-integration/multilingual/RESPONSABILITES_DEPOTS_DIK_V6.md)
- [docs/2-Technical-Reference/40-integration/multilingual/CODE_A_METTRE_A_JOUR_MULTILINGUE.md](2-Technical-Reference/40-integration/multilingual/CODE_A_METTRE_A_JOUR_MULTILINGUE.md)
