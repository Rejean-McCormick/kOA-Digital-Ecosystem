<!-- koa-lexical-patrimony-20261223:begin -->
> **Actualisation linguistique — 23 décembre 2026.** Le patrimoine lexical est désormais inventorié avec sources datées, chemins et accès existants. C0 reste autorité de localisation des dépôts; la feuille de route distingue l’existant du complément proposé. Lire [l’actualisation et les instructions de reprise](RESSOURCES_LEXICALES_ET_COMPLEMENT_2026-12-23.md) avant ce chantier. Les contrats propriétaires, verrous, pins et décisions explicites restent prioritaires. Aucun build, test terrain, admission, activation ou publication n’est déclenché par cette note.
<!-- koa-lexical-patrimony-20261223:end -->

# Architecture linguistique kOA — SenTient ↔ Kristal ↔ SemantiK

**Décision de travail du 21 décembre 2026 — cible candidate, non normative.** Référence : snapshot SmartDump kOA reçu le 21 décembre (export UTC 22 décembre), audit SenTient du même jour, snapshots upstream et rapports précédents. Cette page ne qualifie aucune nouvelle release. Lire en premier les AGENTS et contrats propriétaires.

## Parcours et autorités

```mermaid
flowchart LR
 T[Texte source] --> ST[SenTient : interprétations candidates]
 D[diK : formes / sens / références] --> ST
 GF[GF / RGL / cadres WordNet] --> ST
 SK[Skope : preuves structurées] --> ST
 E[EncyK : sources autorisées] --> D
 ST --> KZ[Kristalizer / contrôles candidat]
 SK --> KZ
 KZ --> K[Kit / Framework : Kristal admis par propriétaire]
 K --> SA[SemantiK Architect : communication]
 D --> SA
 GF --> SA
 SA --> L[GF : réalisation linguistique]
 WB[GF Wordbench : qualification] -. preuve .-> GF
 OB[GF Observatory : observation] -. lecture .-> WB
```

Le profil EncyK assisté par IA et le parcours direct Skope/Kristalizer sont distincts. SenTient n'est pas un passage obligé des sources structurées. Spek assure la surface éditoriale, Defluens orchestre, Runtime Orchestrator gère les promotions qualifiées et ne déclare pas le sens.

## Ressources à réutiliser (existantes, non assimilées à un runtime qualifié)

| Ressource | Usage | Limite |
|---|---|---|
| diK V6 alpha7 / R4–R7 / ML6 | Q/P, labels, alias, formes, sens, attestations | 121 780 373 Q/P selon rapport du snapshot 2026-09-22; 637 codes en réserve, 82 matérialisés avec mul/nb; pas de couverture grammaticale déduite |
| GF-Core 3.12 / GF-RGL | Syntaxe abstraite/concrète, parse et linearize, morphologie | Moteur réel à valider pour le Pack 02 SenTient; runtime et profils indépendants |
| GF WordNet / VerbNet | Fonctions, sens, cadres et rôles | 545 occurrences de cadres, 538 IDs composites distincts dans examples.txt de l'audit; version WN3.1 et doublons conservés; pas de validation de sens automatique |
| Wikidata L/S/F, CILI, OMW, Cygnet | Morphologie, candidats sens–notion | WN3.0/3.1 et ILI ne sont pas interchangeables; provenance et preuves |
| UniMorph, Kaikki, Harvester et lexiques EncyK | Ressources de formes/observations | Périmètre et droits locaux, pas de dictionnaire concurrent |
| GF-Wikidata | Modèles connaissance→expression, P/Q, qualificateurs | Templates NLG, non réversibles automatiquement; ressources complètes non livrées |
| gf-wikidata-tools | Construction lexicale, corpus annotés | UDPipe et pondérations/first parse : ne pas utiliser tels quels dans le profil strict; 46 889 entrées JSON, 80 687 enregistrements CoNLL-U dans les archives précédentes, pas un gold indépendant |
| Ninai / Udiron | Étude des représentations et grammaires du sens | Inspirer une correspondance, pas imposer de dépendance ni compatibilité |
| OpenRefine / OpenTapioca / Falcon2 / Wikidata-Toolkit | Patrons de collecte, rapprochement et révision | RC3 avec Sentence Transformers n’est pas le profil strict; ne pas reprendre un classement appris ni dupliquer diK/Skope |

GFF_to_Wikidata_importer = import génomique, hors périmètre. Les clones de recherche sont des sources de référence, non des dépôts à modifier dans ce pack; garder leurs commits épinglés et licences. Ne pas lancer les téléchargements/compilations lourdes de GF WordNet par défaut.

## Contrat conceptuel candidat (pas nouveau schéma wire)

Entrée : texte original, locale explicite, bornes de texte, source et révision/périmètre. Sortie : ensemble borné d'analyses GF, ancrages textuels et IDs typés, interprétations avec rôles et relations, polarité, modalités, temps et qualificateurs, preuves/lacunes et alternatives. Distinguer assertion exprimée et fait admis. Aucune génération d'identité canonique par SenTient. L'adaptateur de sortie doit consulter les contrats propriétaires réels; ne pas inventer de schéma Framework ou transformer une proposition en assertion acceptée.

## Roadmap anti-drift et gates

| Jalon | Critère | État de reprise |
|---|---|---|
| U0–U1 | Cap et audit source | établis dans la conversation et audit 21 décembre |
| U2a | Pilote limité | Pack 01 : 19 tests, 36 cas contrôlés selon rapport reçu |
| U2b | GF réel fr/en, AST, alternatives et reproductibilité | **à exécuter** Pack 02 avec GF local; aucun résultat reçu dans ce snapshot |
| U3 | Composition : cadres, relations, négation, portée, quantité, modalité, temps | à construire après U2b |
| U4 | Raccord lecture seule diK/Skope | à valider sur ressources présentes, sans reconstruire |
| U5 | Proposition conforme aux propriétaires et cycle SemantiK | à définir et tester; pas de mutation canonique |
| U6 | Corpus indépendant, régressions et métriques | à qualifier |
| U7 | Exploitation et promotion autorisées | non livré |

Les 48 tests unitaires diK et 6 contrôles ciblés sur fixtures exécutés dans la conversation ne certifient ni W: ni un raccord SenTient. Les anciens 28/28 réalisations Defluens sont des preuves candidates dans leur périmètre. Ne pas refaire ces tests pour la seule documentation. Mesurer séparément couverture lexicale, morphologique, grammaticale, sémantique et éditoriale; un parse réussi n’est pas forcément une interprétation exacte. Comparer le sens plutôt que les chaînes. Aucune estimation quantitative de couverture d’une langue sans mesures.

## Invariants de reprise

- **Cap :** texte → interprétation sémantique candidate (SenTient) → validation par les propriétaires → Kristal → plan et réalisation (SemantiK Architect / GF). Le parcours direct Skope/Kristalizer et les voies EncyK assistées par IA restent distincts et valables. SenTient est facultatif pour une source déjà structurée.
- **Profil strict candidat :** aucune inférence par modèle entraîné à l'exécution (pas de LLM, embeddings, classifieur neuronal, classement appris). Ressources externes produites par des méthodes statistiques : observations avec provenance et politique explicite, jamais vérité ni sélection implicite; leur admission reste à décider. IA de développement et moteur d'exécution sont distincts.
- Une forme, un lexème, un sens, une fonction GF, un synset/ILI et un Q/P sont des identités distinctes. KQ/KP exige son namespace et le contrat autorisé; l'espace projeté `wikidata` ne crée aucune équivalence dans un autre namespace. KA/KS et valeurs demeurent sous autorité Framework/producteur. Aucun rapprochement par chiffres, similarité, score ou traduction seul.
- Ne pas masquer ambiguïtés, absence, recherche tronquée, déclarations non vérifiées, fallback affichage, modalité, négation, temporalité ou provenance. Un repli anglais de diK n'est pas une traduction grammaticale de la langue demandée.
- Réutiliser ressources et reçus existants. Ni appel réseau implicite, ni recompilation globale de diK, ni nouveau dump, ni activation RuntimeSet, ni écriture canonique, ni publication/push. Une action autorisée suit les contrats et tests du propriétaire.
- Ne jamais annoncer une capacité opérationnelle ou une certification depuis un plan, une fixture ou une sélection de langues. Conserver les anciens contrats, preuves, historiques et versions dans leur périmètre; toute évolution incompatible nécessite une décision du propriétaire.

## Navigation et inventaire

La source C0 demeure `docs/inventory/repositories.json`, `additional-repositories.v1.json`, `companion-tools.v1.json`. Le guide IA central est [Navigation IA](../../../ai/SENTIENT_LINGUISTIC_NAVIGATION.md); consulter aussi [routes des onze dépôts](SENTIENT_LINGUISTIC_ROUTES.md).
