# kOA · Parcours de travail

**Complément au Codex des flux de travail**  
Édition 1.1 · Graph, Audit et Mosaic · 20 décembre 2026

Lire G01 à G04 pour les parcours de référence et K01 à K06 pour les applications. K07 à K09 relient les 24 chaînes aux questions des utilisateurs. Appliquer K10 à la mission demandée. Les propositions restent à valider avec les personnes concernées.

---

## K00 · Du parcours décrit au travail réel

**kOA décrit déjà comment ses systèmes coopèrent. Le défi apparaît quand une personne quitte une section. Retrouve-t-elle l’affaire choisie, le prochain geste utile et la preuve qui lui permettra de continuer ?**

### Commencer par l’expérience existante

Le dépôt de coordination kOA-Digital-Ecosystem, dit C0, décrit [cinq parcours d’ensemble](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/journeys.md) et [24 chaînes fonctionnelles cibles](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/README.md). Le dépôt kOA-Digital-Ecosystem-GitHub-Audit réunit la cartographie de Graph et les outils de vérification d’Audit. [Connexions](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/koa-connections.js#L41-L51) relie ces vues à des situations humaines mises en récit dans Mosaic.

Un seul scénario peut mobiliser plusieurs chaînes. [HospitalOps](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/koa-world-connections.v1.json#L758-L786) renvoie à la lecture, à l’exécution, au contexte, à la langue, au domaine médical et à la présentation publique. Ces six références aident à retrouver les responsabilités. La personne accompagnée demande simplement si son retour est toujours assuré.

### Guide de lecture

| Fiche | Point de passage | Constat ou objectif |
| --- | --- | --- |
| G01 | Graph et Mosaic | Retrouver le trajet et ses branches. |
| G02 | Graph vers la fiche | Ouvrir Orgo depuis le bon nœud. |
| G03 | HospitalOps | Réorganiser le retour après un retard. |
| G04 | Audit et chantier | Limiter les arrêts aux actions dépendantes. |
| K01 et K02 | Konnaxion et Orgo | Conserver le sujet ou la tâche choisie. |
| K03 | Décision et retour | Éprouver la boucle décrite dans Graph. |
| K04 et K05 | Skope et Koali Spaces | Distinguer accord, attente et disponibilité. |
| K06 | Klinik | Reprendre une revue après correction. |
| K07 à K09 | 24 chaînes de C0 | Définir la sortie de chaque parcours. |
| K10 | Consigne pour l’IA | Concevoir et tester les passages. |

> **Périmètre**  
> Archive partielle de 99 projets et 6 494 documents vérifiés contre le manifeste, complétée par les révisions GitHub citées. Cinq essais isolés sur des extraits de code. Aucun essai en production ni changement des dépôts.

---

## G01 · Choisir le trajet avant le logiciel

**Deux personnes peuvent entrer dans Orgo pour des raisons différentes. L’une veut savoir qui a exécuté une décision. L’autre doit réorganiser le retour d’une personne après un retard. Elles ont besoin de retrouver leur propre affaire.**

### Lire le parcours à trois échelles

| Point de départ | Ce que kOA décrit déjà | Décision de conception |
| --- | --- | --- |
| [Graph](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/focused-graph.js#L148-L199) · trajet | Une ligne centrale, des branches rattachées à une étape et des liens sélectionnables. | Garder la suite ordinaire en vue. Proposer chaque détour là où il devient utile, avec une voie de retour. |
| [Mosaic](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/ksm-scenario-alignment.js#L52-L69) · situation | Le scénario est lié au parcours et, si on en sélectionne un, au nœud, au lien ou à la branche. | Demander ce qui arrive à la personne. Retenir le rôle et l’étape précise où le plan peut changer. |
| [Audit](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/UX_REFACTOR_GUIDE_V2.md#L7-L26) · vérification | Une question mène à une source, à la fiche du système, puis à une campagne datée lorsqu’elle existe. | Permettre d’inspecter la preuve de l’objet courant et de reprendre le travail au même endroit. |

### Ce qui est déjà cartographié

Le [registre figé](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/focus-paths.json) contient quatre parcours. Le [lecteur de Graph](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/focused-graph.js#L253-L274) ajoute ici [eKole](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/inventory/graph-path-ekole.v1.json) comme cinquième parcours en aperçu. Les deux passages par Konnaxion dans [Décision → Travail → Retour](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/focus-paths.json#L23-L146) ont des fonctions différentes. La personne part d’une décision et revient consulter ses effets. Les quatre liens sont qualifiés sur un périmètre local.

Pour chacun des [13 scénarios reliés à Graph](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/ksm-scenario-alignment.v1.json), j’ai retrouvé dans [Mosaic](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/cedb255aa7d4f0361ccfd788705bf400f0b3c2cb/src/data/ksm-world-detail.v1.json) le même identifiant de monde et le même nombre d’étapes et de tâches. Au total, 70 étapes et 153 tâches distinctes sont prévues. [Connexions](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/koa-world-connections.v1.json) associe ces mondes à 13 des 24 chaînes de C0. [Quatorze correspondances proposées](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/koa-connections.json#L886-L999) entre chaînes et parcours servent à la navigation et restent à réviser.

> **Avant de créer un raccourci**  
> Comparer les versions. Une [branche figée](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/focus-paths.json#L232-L237) décrit une demande d’Orgo vers Da’at. Le [registre C0 consulté](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/inventory/graph-focus.v1.json#L230-L235) la classe comme historique. La garder lisible avec sa date et vérifier l’autorité actuelle avant de proposer une action.

---

## G02 · Filtrer et ouvrir sont deux gestes

**Dans Graph, je choisis Orgo. Si j’active « Fiche application », je m’attends à lire la fiche d’Orgo. La liste peut aider à explorer les systèmes voisins une fois que je suis arrivé.**

### Essai isolé sur le parcours HospitalOps

| Geste rejoué | État obtenu | Ce qu’il permet de vérifier |
| --- | --- | --- |
| [Entrer par le nœud](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/focused-graph.js#L289-L295) orgo-work | Le graphe identifie Orgo. Sans paramètre app, l’annuaire choisit Konnaxion par défaut. | Le nœud et la fiche sont deux sélections indépendantes. |
| Activer [Fiche application](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/focused-graph.js#L71-L89) | La liste montre LevelUpDiag-Orgo, Orgo et Orgo-Worlds. La fiche active reste Konnaxion. | La recherche reçoit le nom. La sélection précise reste à faire. |
| Sélectionner [Orgo dans la liste](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/atlas.js#L574-L587) | Le dépôt actif devient Orgo. La route reçoit app=Orgo. | Cette seconde opération contient déjà le comportement attendu du premier clic. |

_Essai Node sur l’inventaire de référence de 49 dépôts, avec les fonctions extraites du graphe et de l’annuaire, des éléments de page simulés et sans accès réseau. Vérification de la sélection interne. Le rendu dans un navigateur reste à contrôler._

### Le bon geste existe dans le même dépôt

Essai témoin. J’ai rétabli Konnaxion comme fiche active et sélectionné Orgo comme objet du contrôle. Dans Validations, [le lien contextuel](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/atlas.js#L335-L338) transmet le dépôt exact à [selectRepo](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/atlas.js#L674-L681). Un clic a suffi pour activer Orgo. Le lien du graphe utilise [le filtre de l’annuaire](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/atlas.js#L812-L814). [Connexions](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/koa-connections.js#L13-L16) sait aussi composer une adresse de fiche reconnue au [chargement](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/atlas.js#L805-L808).

**Changement proposé.** À partir d’un nœud identifié, sélectionner son dépôt dès que l’annuaire est prêt. Conserver le parcours, le scénario et l’étape pour le retour. Si la cible est inconnue, expliquer pourquoi elle manque et laisser la carte accessible. Une branche à plusieurs propriétaires demande un choix explicite.

> **Essai d’acceptation**  
> Partir d’une fiche différente, ouvrir Orgo, puis revenir à HospitalOps. Refaire le trajet après actualisation et avec un filtre qui exclut Orgo. Vérifier le nom dans le détail, le nœud retrouvé et la restauration du filtre.

---

## G03 · Quand l’examen prend du retard

**« Est-ce que mon transport sera encore là après l’examen ? » Cette question impose de rapprocher l’horaire et le retour dans l’espace de coordination. La personne ne devrait pas avoir à transmettre elle-même le changement entre services.**

### Le scénario et son aménagement proposé

[HospitalOps](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/ksm-scenario-alignment.v1.json#L693-L705) prévoit six étapes et treize tâches. Dans [les étapes T3 à T5](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/cedb255aa7d4f0361ccfd788705bf400f0b3c2cb/src/data/ksm-world-detail.v1.json#L980-L1069), le retard menace le trajet de retour. Le schéma propose comment organiser les postes de travail autour de cet événement. Chaque rôle garde un accès limité à sa mission.

```mermaid
flowchart TD
    A["T3 · Retard signalé"] --> B["T4 · Revoir le trajet"]
    A --> C["T4 · Revoir les consignes touchées"]
    B --> D{"Trajet reconfirmé ?"}
    D -->|Non| B
    D -->|Oui| E["T5 · Réunir les confirmations"]
    C -->|Consignes approuvées| E
```

### Ce que chaque personne retrouve

**Coordination.** La file « Retours à reconfirmer » ouvre le séjour concerné, la dernière confirmation et le changement horaire. Une nouvelle demande reste en attente jusqu’à la réponse. En fin de quart, le prochain responsable retrouve cette attente et la relance prévue.

**Équipe habilitée.** Elle reçoit uniquement les éléments qui nécessitent une revue. Une réservation modifiée ne change aucune consigne clinique. Une ancienne réponse reste liée à la version qu’elle concernait.

**Personne accompagnée.** Elle voit si le trajet est encore valable ou en attente de confirmation. Les indications écrites et parlées sont révisées pour sa variété linguistique, avec recours à une personne qualifiée et solution hors ligne.

> **Épreuve de reprise**  
> Simuler deux retards successifs. Faire arriver la réponse au premier après le second. Elle reste dans l’historique et le trajet actuel reste à confirmer. Ce [scénario synthétique](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/cedb255aa7d4f0361ccfd788705bf400f0b3c2cb/docs/KSM-WORLD-DETAIL-1.0.md#L6-L14) reste à éprouver avec les équipes et les personnes concernées.

---

## G04 · Quand faut-il suspendre le travail ?

**Dans Audit, un fichier peut changer entre la découverte et l’archivage. Sur un chantier, une conduite peut interrompre une partie du travail. Dans les deux cas, il faut savoir ce qui est encore utilisable et qui peut autoriser la suite.**

### Une règle déjà appliquée dans kOA Audit

Le lanceur demande [l’accord avant de joindre les rapports découverts](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/kOA_GitHub_Audit_Launcher.pyw#L1938-L1969). Pour une pièce dont l’empreinte attendue a été retenue, [le contrôle à l’archivage](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/koa_audit/campaigns.py#L453-L457) interrompt la création si le contenu a changé. L’opérateur doit refaire l’aperçu. L’application [vérifie l’archive](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/koa_audit/campaigns.py#L594-L642) et [vide la préparation après succès](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/kOA_GitHub_Audit_Launcher.pyw#L1994-L2007). Une erreur laisse la préparation disponible pour la reprise.

### Trois transpositions à éprouver

| Cas | Ce qui doit attendre | Ce qui demeure disponible |
| --- | --- | --- |
| [Chantier](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/cedb255aa7d4f0361ccfd788705bf400f0b3c2cb/src/data/ksm-world-detail.v1.json#L78-L116) · conduite imprévue | Les travaux qui dépendent de la zone touchée. La réouverture attend [inspection et autorisation](https://github.com/Rejean-McCormick/Koali-Scenario-Mosaic/blob/cedb255aa7d4f0361ccfd788705bf400f0b3c2cb/src/data/ksm-world-detail.v1.json#L153-L218). | Le signalement et la relève restent visibles. Les tâches indépendantes autorisées peuvent continuer. |
| Skope · lot remplacé, K04 | L’import du lot B exige que l’opérateur examine B et donne son accord. | Garder l’inventaire, les critères de recherche et la trace du lot A. Retirer l’accord de l’action courante. |
| HospitalOps · retard, G03 | La confirmation d’un trajet incompatible avec le nouvel horaire. La révision des messages touchés. | Conserver les préférences linguistiques, l’aide déjà demandée et les autres étapes toujours valides. |

### Consigne pour l’IA

> Choisis une perturbation plausible. Trace ses effets sur les actions qui en dépendent. Nomme la personne qui peut lever chaque arrêt, la preuve qu’elle doit examiner et ce que son collègue retrouve à la relève. Rejoue une réponse tardive.

> **Limite de la transposition**  
> Dans Audit, une seule pièce modifiée peut empêcher de figer l’archive entière. Déterminer l’unité qui doit rester cohérente avant de découper le travail. Toute indépendance incertaine est à faire examiner.

---

## K01 · Le sujet disparaît au premier relais

**Dans ethiKos, un citoyen vient de lire le résultat du sujet 47. Il choisit « Suivre l’impact ». La vue initiale exclut le 47 et peut lui montrer un autre sujet.**

### Reconstitution sur trois sujets fictifs

| Sujet | Dans Résultats | État du suivi dérivé | Visible en suivi actif |
| --- | --- | --- | --- |
| 47 · clos | Oui | Completed | Non |
| 49 · archivé | Oui | Blocked | Non |
| 88 · ouvert | Non | In-Progress | Oui |

_Essai isolé. Le filtre des résultats, les conversions, le lien et le filtre du suivi ont été rejoués sur le même jeu de données. La comparaison suppose des sujets inchangés et accessibles._

**Départ.** Le [service des résultats](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/services/decide.ts#L274-L306) garde les sujets clos ou archivés avec leur identifiant. Le [lien de chaque ligne](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/app/ethikos/decide/results/page.tsx#L194-L205) ouvre la même destination, /ethikos/impact/tracker?sidebar=ethikos. Seule la famille de navigation voyage avec le clic.

**Arrivée.** Le [service de suivi](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/services/impact.ts#L127-L149) convertit les états du sujet. Le [filtre initial](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/app/ethikos/impact/tracker/page.tsx#L174-L232) ne conserve que les états [planifiés ou en cours](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/app/ethikos/impact/tracker/page.tsx#L104-L106). Aucun des deux sujets sélectionnables ne passe ce filtre. L’utilisateur peut élargir la liste et chercher de nouveau.

### Une deuxième difficulté subsiste après le clic

Le [suivi](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/frontend/services/impact.ts#L319-L350) construit ses lignes à partir des sujets. Changer le statut du suivi envoie une demande de modification du sujet lui-même. La fermeture du débat ne prouve pas l’exécution du travail. L’auteur du sujet ne constitue pas non plus une preuve d’affectation dans Orgo.

**Correction proposée.** Ouvrir le suivi du sujet choisi, même hors du filtre courant, et conserver le retour à la liste initiale. Séparer dans les textes et les actions la consultation, la décision publiée, l’exécution et son résultat. Sans preuve accessible, présenter « Exécution non confirmée ».

> **Critère de réussite**  
> Pour 47 et 49, un geste retrouve le bon sujet sans recherche. Un retour restaure la liste. Lire le suivi ne change aucun état. Si l’accès a changé, expliquer la limite sans révéler le contenu protégé.

---

## K02 · Une carte doit ouvrir sa propre tâche

**Le modèle d’interaction d’Orgo donne déjà la direction. Une personne peut changer de point de vue sur le travail tout en gardant le même dossier, la même histoire et les mêmes responsabilités.**

### Ce qui existe déjà

Le [modèle d’interaction d’Orgo](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/docs/Technical-Reference/ORGO_INTERACTION_MODEL.md) place la situation dans un dossier (Case) et l’action à réaliser dans une tâche (Task). La vue [Today](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/InteractionSurfaces.tsx#L219-L249) demande les tâches attribuées à l’utilisateur. Les deux ouvertures de la [carte d’action](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/InteractionSurfaces.tsx#L185-L205), son titre et « Open », visent tasks/{id}.

### Ce que décide le profil

Le [profil Operations](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/profiles.ts#L169-L190) comprend la collection tasks. My Work comprend my-work, mais exclut tasks. La [résolution de la section](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/OrgoApp.tsx#L113-L126) revient alors à l’accueil du profil, ici today, lorsque celui-ci est autorisé.

| Profil maintenu | Chemin évalué | Section retenue | Résultat attendu |
| --- | --- | --- | --- |
| Operations | tasks/T42 | tasks | Détail de T42 |
| My Work | tasks/T42 | today | Détail de T42 |
| My Work | my-work/T42 | my-work | Détail de T42 |

_Essai isolé de la résolution de section avec toutes les permissions simulées. La deuxième ligne révèle le repli. La troisième essaie une destination existante. Le navigateur complet et la persistance du profil restent à vérifier._

### Changement minimal

Pour une tâche personnelle, choisir une route admise par le profil et les droits. Orgo sait déjà [ouvrir une tâche depuis my-work](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/OrgoApp.tsx#L174-L234). Vérifier aussi le droit au dossier après navigation. Si la tâche a été réattribuée, proposer une sortie sûre qui conserve l’intention de départ.

À la fin de la tâche, montrer la preuve conservée et le travail restant dans le dossier. Permettre le retour à la liste mise à jour, au voisinage de la tâche précédente.

> **Test en navigateur**  
> Cliquer sur le titre puis sur « Open » dans les deux profils, actualiser, revenir en arrière et répéter après réaffectation. Vérifier l’identifiant du détail ouvert et le contenu de la file au retour.

---

## K03 · De la décision à l’effet constaté

**Appliquons la boucle [Décision → Travail → Retour](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/data/focus-paths.json#L23-L146) à un cas fictif. Un comité approuve une rampe à la bibliothèque. La consultation est close. La personne veut savoir si la rampe existe et comment le vérifier.**

### J2 · Éprouver la boucle de Graph avec une personne

| Lieu et rôle | Fait disponible | Suite offerte et preuve attendue |
| --- | --- | --- |
| Sujet · citoyen | La consultation est close. | Consulter le résultat du sujet exact. Retrouver la décision associée si elle existe et si elle est visible. |
| Décision · responsable | La décision a été publiée. | Si une exécution est requise et autorisée, la demander explicitement. Conserver la référence de la demande. |
| Suivi · émetteur | La demande est en file, puis Orgo accepte un signal. | Afficher ces deux faits séparément. Conserver le suivi jusqu’à ce que l’affectation soit confirmée ou qu’un recours soit nécessaire. |
| Dossier · coordination | Orgo a créé le dossier et les tâches nécessaires. | Vérifier le périmètre et attribuer les actions. Le responsable de la prochaine étape est visible selon les droits. |
| Tâche · équipe terrain | L’équipe déclare le travail fini. | Joindre la preuve exigée. Le rôle désigné vérifie le résultat ou demande une correction liée au même dossier. |
| Sujet · citoyen | Le retour autorisé est rattaché à la bonne décision. | Consulter le résultat partageable et sa date. Si la correction reste ouverte, indiquer le suivi permis. |

### Ce que les sources permettent d’affirmer

[Publier et demander l’exécution](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/backend/konnaxion/ethikos/api_views.py#L1017-L1071) sont deux opérations. La réponse 202 atteste la mise en file. Le [reçu d’Orgo](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/api/src/orgo/modules/interaction-kernel/interaction-kernel.service.ts#L152-L201) identifie un signal et une version du processus. Il ne désigne pas un exécutant. [L’affectation](https://github.com/Rejean-McCormick/Orgo/blob/117d7e99b1014243e94a25ddec7d13f77afa1708/apps/web/src/orgo/OrgoApp.tsx#L1093-L1129) est distincte. Konnaxion [enregistre le retour](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/backend/konnaxion/ethikos/ik_bridge_views.py#L62-L84). La [lecture par sujet examinée](https://github.com/Rejean-McCormick/Konnaxion/blob/860e0d1e50d0b9d233177dfb8fbdbae5b69a6d58/backend/konnaxion/ethikos/api_views.py#L186-L201) est réservée au scénario synthétique Mosaic.

> **Niveau de preuve**  
> Le rapport du [21 septembre 2026](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/status/2026-09-21-konnaxion-orgo-ik-e2e-qualification.md) documente les deux échanges en environnement local. La [revue A19.2](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/inventory/KOADIAG_OPERATIONS.md) ne qualifie aucun flux dans son périmètre. La continuité humaine décrite ici reste à éprouver. Le [retour propre à Mosaic](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit/blob/bba6826cc1236bca600ef70c11cecf389612d196/docs/assets/ksm-scenario-alignment.js#L12-L15) reste distinct du contrat générique.

---

## K04 · La confirmation appartient au lot

**L’opérateur achève un inventaire dans Skope. Il dispose déjà du bon lot. Le passage suivant lui demande pourtant de fournir une longue référence et de confirmer l’importation.**

### Un aller-retour évitable

Le [suivi de collecte](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/skope/static/app.js#L381-L390) retient le lot complet. La [fenêtre de résultats](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/skope/static/results.js#L11-L45) en montre les huit premiers caractères et propose des opérations sur le ZIP. L’identifiant entier figure aussi au bout du [chemin de travail](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/skope/massive.py#L46-L59). Le panneau [EncyK Intake](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/skope/static/index.html#L90-L101) demande 32 caractères et un accord explicite.

### Essai isolé avec deux lots fictifs

| Geste | État observé | Comportement proposé |
| --- | --- | --- |
| Choisir le lot A | Import désactivé. | Préparer A sans importer. |
| Confirmer A | Import activé. | Associer l’accord à A. |
| Remplacer A par B, autre identifiant valide | Case encore cochée, import toujours activé. | Effacer la confirmation. Présenter B et demander un nouvel accord. |

_Le gestionnaire [encyk-intake.js](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/skope/static/encyk-intake.js#L11-L51) a été exécuté avec champs simulés et réseau fictif. Seule une lecture de statut simulée a eu lieu. Aucun import n’a été lancé._

**Correction proposée.** Depuis le résultat terminé et prêt, offrir « Préparer cet inventaire dans EncyK ». Le panneau reçoit le lot exact et le nombre de QID. Reprendre le contrôle d’Audit en G04 et redemander l’accord si le lot change. Un retour au résultat doit conserver la sélection.

### Le dépôt de preuves est une autre opération

L’admission d’un inventaire dans EncyK ne transfère aucun fichier à la Médiathèque. Pour un lot de preuves constitué séparément, le [plan Médiathèque](https://github.com/Rejean-McCormick/Mediatheque/blob/9bddc606c543280b2e651fae7d5c76d09b5f5e70/05_TOOLS/ImportEncyKHandoff.py#L70-L90) vérifie les fichiers avant que l’acceptation contrôle la destination. Le [contrôle du reçu](https://github.com/Rejean-McCormick/Skope/blob/32c52b94dba83e27bb69a3b3c16a1c8cc0352cc6/encyk/00_system/tools/scope-builder/scripts/verify_mediatheque_receipt.py#L85-L94) rappelle qu’il reste à vérifier les données dans l’instance choisie.

> **Test de passage**  
> Choisir deux lots de même préfixe. Après le changement, aucun import n’est possible avec l’ancien accord. Distinguer à l’étape suivante « fichiers vérifiés », « destination prête » et « dépôt confirmé ».

---

## K05 · Une file vide peut cacher une panne

**Au début du quart, la personne consulte Tâches. Elle doit pouvoir distinguer « je suis à jour » de « je dois vérifier dans Orgo ». C’est une décision de travail qui dépend de la qualité de la lecture.**

### Le comportement observé

Le [registre consulté](https://github.com/Rejean-McCormick/Koali-Spaces/blob/7538127f777e95b9049bb45f45967aad199c8928/src/lib/global-providers/registry.server.ts#L1-L8) contient deux listes vides de fournisseurs, pour les tâches et la recherche. La [route des tâches](https://github.com/Rejean-McCormick/Koali-Spaces/blob/7538127f777e95b9049bb45f45967aad199c8928/src/app/api/global/tasks/route.ts#L7-L11) peut renvoyer une réponse 503 avec une liste vide. Le [composant Tâches](https://github.com/Rejean-McCormick/Koali-Spaces/blob/7538127f777e95b9049bb45f45967aad199c8928/src/components/global/TasksSurface.tsx#L26-L48) consomme la liste sans distinguer ce statut. En cas d’échec du réseau, il la vide également.

| Entrée simulée | État final de la liste | Proposition pour la personne |
| --- | --- | --- |
| Lecture réussie, zéro tâche | Vide | Aucune tâche dans les sources consultées. Préciser le périmètre et l’heure. |
| Service indisponible, 503 | Vide | État inconnu. Réessayer ou ouvrir le produit d’origine autorisé. |
| Erreur réseau | Vide | Lecture impossible. Donner un chemin de secours. |
| Lecture réussie, une tâche | Une ligne | Ouvrir le travail correspondant dans le bon contexte. |

_Essai isolé du chargement de la liste. Aucune application distante n’a été appelée. Une absence de fournisseur ou un échec partiel doit également être distingué côté serveur._

### Réutiliser l’accueil existant

Le [plan de travail Koali](https://github.com/Rejean-McCormick/kOA-Linux-Koali/blob/787fabd6e95eca7ff2cc63cb3a5f6deecd03b008/docs/KOALI_MAJOR_UPDATE_SPEC_2026-09/10-work/01-remaining-work.md#L46-L88) prévoit déjà reprise, attention, fraîcheur et projections Orgo. Il est marqué comme projet. Le paramètre [ks_surface](https://github.com/Rejean-McCormick/Koali-Spaces/blob/7538127f777e95b9049bb45f45967aad199c8928/docs/04-shell/06-state-restoration.md) restaure l’intention de présentation. Il ne garantit pas la récupération d’un dossier.

Le [calcul de l’adresse cible](https://github.com/Rejean-McCormick/Koali-Spaces/blob/7538127f777e95b9049bb45f45967aad199c8928/src/lib/global-providers/execute.server.ts#L79-L83) utilise une route déclarée. Pour chaque tâche admise, vérifier qu’un clic ouvre bien la bonne instance et la bonne tâche. Si seule la liste est disponible, annoncer clairement « Ouvrir la liste ».

> **Ordre proposé**  
> Corriger d’abord la distinction entre absence et indisponibilité. Vérifier ensuite la reprise native dans Orgo. N’ajouter la projection Koali qu’une fois ce retour fiable. Conserver l’accès autonome aux produits.

---

## K06 · Le modèle de reprise existe déjà

**Klinik fournit un bon point de départ pour le reste de kOA. Une personne peut commencer par des chemins différents, retrouver le même épisode et distinguer un accusé de réception d’une prise en charge.**

### Trois décisions de conception à conserver

**Plusieurs entrées vers le même épisode.** Le [guide d’entrée](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/docs/ENTREE_GENERALE.md#L1-L7) propose raccourcis, choix guidé et motif non précisé. « Mes recueils » rouvre le travail. Le dossier restitue la révision et la chronologie.

**Responsabilité explicite.** Le [parcours de reprise documenté](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/docs/ENTREE_GENERALE.md#L9-L17) distingue auteur, équipe destinataire, attente d’accusé, réception et prise en charge. Une correction après transmission replace la révision en attente tout en conservant l’attribution. Le mode local de recueil reste limité au poste.

**Révision après clôture.** Le [parcours de simulation](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/docs/LIVRAISON_UNIFIEE.md#L15-L23) sépare la fin de la tâche du résultat. Dans le [test fourni](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/tests/test_unified_episode.py#L80-L116), corriger un résultat après signature rouvre la revue et conserve la précédente valeur ainsi que l’histoire de l’épisode.

### Comment transposer le principe

| Situation | Continuité attendue | Preuve à demander |
| --- | --- | --- |
| Décision civique | Les résultats et le suivi restent rattachés au même sujet. | Décision, demande et effet liés sans confondre leurs états. |
| Lot documentaire | L’accord reste lié à l’inventaire examiné. | Référence complète et version avant l’import. |
| Tâche terrain | Une correction vise l’obligation précise à revoir. | Historique conservé et nouvelle revue confiée. |

### Frontière à préserver

[Klinik](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/inventory/KLINIK_TRANSITION.md) porte le dossier privé. [Pathos](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/docs/CONSOLIDATION.md) fournit des connaissances en lecture seule dans le périmètre prévu. Le [reçu de tâche étudié](https://github.com/Rejean-McCormick/Klinik/blob/07dad2cc83656d97c820f11ef18b4db60dad022b/backend/klinik/episode_tasks.py#L14-L34) est produit par un simulateur local. Cette preuve ne permet pas de conclure à une transmission vers une instance Orgo distante.

> **Test non clinique**  
> Avec des données fictives, interrompre la simulation après la fin de tâche, avant le résultat. Vérifier qu’aucun résultat n’est inventé. Corriger ensuite une valeur fictive après signature et retrouver la revue attribuée. Validation en situation réelle non effectuée.

---

## K07 · Du savoir à la décision

**Pour chaque chaîne de C0, voici une question d’utilisateur et une sortie à éprouver. Les destinations proposées décrivent le travail souhaité. Chaque lien FC ouvre la spécification cible du dépôt.**

### Sélectionner, vérifier et utiliser

| Chaîne | Question de l’opérateur | Destination et condition de sortie proposées |
| --- | --- | --- |
| [FC-01](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-01-research-and-acquisition.md) · Acquisition | Quel inventaire ai-je retenu ? | Revenir au périmètre choisi ou préparer le lot exact dans EncyK. Accord explicite et inventaire non canonique. |
| [FC-02](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-02-source-custody.md) · Conservation | Où mes preuves ont-elles été déposées ? | Revenir à la source avec l’instance, la version et un reçu vérifiable. Montrer ce qui reste à contrôler. |
| [FC-03](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-03-mapping-and-lexical-preparation.md) · Alignement | Les deux termes parlent-ils de la même chose ? | Ouvrir la comparaison dans son contexte. Conserver le doute, la décision humaine et le retour à la liste. |
| [FC-04](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-04-semantic-authoring.md) · Création | Quelle référence suis-je en train de modifier ? | Retrouver l’espace local, le profil et les erreurs à corriger. Produire une version privée. |
| [FC-05](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-05-knowledge-release.md) · Diffusion | Quelle version puis-je publier, et où ? | Ouvrir les preuves de qualification et l’accord pour la destination. Revenir au candidat exact en cas de refus. |
| [FC-06](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-06-knowledge-consumption.md) · Lecture | Comment revenir à mon concept après exploration ? | Rétablir la référence, la langue et la vue initiales. Revalider tout lien devenu obsolète. |
| [FC-07](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-07-civic-deliberation.md) · Délibération | Quelle suite a été donnée à mon sujet ? | Distinguer la consultation close, la décision publiée et le suivi de l’exécution éventuelle. |
| [FC-08](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-08-governed-execution.md) · Exécution | Qui agit et qui vérifie le travail ? | Ouvrir la tâche dans le bon dossier. Renvoyer le résultat autorisé à la décision d’origine. |

> **Point d’appui**  
> Le [guide Konstellation](https://github.com/Rejean-McCormick/Konstellation/blob/ef0262a9153787b6136339d4d61aa1456a946802/docs/ai/USAGE_C1.md#L49-L55) documente un aller-retour inter-Kristals et un historique transversal encore incomplet. Tester la reprise après fermeture sur deux concepts portant le même libellé.

---

## K08 · Des scénarios à l’action autorisée

**Un aperçu, une proposition, une approbation et un effet réalisé répondent à des intentions différentes. Chaque passage doit préciser ce que l’utilisateur engage réellement.**

### Distinguer préparer, autoriser et réaliser

| Chaîne | Question de l’opérateur | Destination et condition de sortie proposées |
| --- | --- | --- |
| [FC-09](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-09-world-contexts.md) · Mondes | Dans quel environnement suis-je en train d’agir ? | Revenir au monde et à la version choisis. Signaler un changement de périmètre avant toute action. |
| [FC-10](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-10-education-design.md) · Conception pédagogique | Le scénario est-il prêt à être essayé ? | Ouvrir le plan enseignant. Si un rôle manque, proposer un remplacement à valider. |
| [FC-11](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-11-learning-delivery.md) · Séance | Qu’est-ce qui a été réellement transmis ? | Afficher l’aperçu puis, séparément, l’accord de l’établissement et le reçu de destination si applicable. |
| [FC-12](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-12-language-runtime.md) · Langues | Où la réalisation linguistique a-t-elle échoué ? | Retrouver la langue, la version et le segment en cause. Reprendre après correction sans perdre les autres langues. |
| [FC-13](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-13-editorial-publishing.md) · Édition | Qu’est-ce que le réviseur approuve ? | Revenir au passage et à la source. Séparer relecture, version approuvée et droit de publier. |
| [FC-14](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-14-identity-and-policy.md) · Habilitation | Après authentification, où puis-je reprendre ? | Retrouver l’intention initiale si elle est encore permise. Sinon, fournir une sortie sûre. |
| [FC-15](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-15-agentic-workflows.md) · Travail assisté par IA | Quelle action attend mon accord ? | Ouvrir la proposition et ses conséquences. Distinguer effet confirmé, refus et résultat à vérifier. |
| [FC-16](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-16-platform-lifecycle.md) · Déploiement | Que fait réellement tourner cet hôte ? | Distinguer version construite, autorisée puis active. Garder une voie de retour et sa preuve. |

> **Points d’appui**  
> Le parcours [Ékole Tandem P1](https://github.com/Rejean-McCormick/Ekole/blob/af623745dd4badb6cc7c8febfe4a5e69fd440263/docs/TANDEM_EKOLE_ORGO_PREVIEW_P1.md#L1-L10) est un aperçu synthétique. [Kompose](https://github.com/Rejean-McCormick/Kompose/blob/a21a175fb93c9db3227be2434b34cb65b5c48ed1/README.md#L17-L25) distingue proposition et action. [Spek](https://github.com/Rejean-McCormick/Spek/blob/3da9f4fb65ea0d18400e59772c38ddd42ef44b8c/README.md#L6-L13) distingue aussi proposition, affectation approuvée et publication. Préserver ces séparations dans chaque suite offerte.

---

## K09 · Des accès à la résolution des écarts

**Une bonne reprise répond à deux questions. Qu’est-ce qui peut encore être fait sans risque et qui s’occupe de ce qui reste bloqué ?**

### Retrouver, vérifier et corriger

| Chaîne | Question de l’opérateur | Destination et condition de sortie proposées |
| --- | --- | --- |
| [FC-17](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-17-application-composition.md) · Navigation | La tâche existe-t-elle encore dans cette application ? | Ouvrir la cible autorisée. Si elle est indisponible, annoncer la limite et offrir un retour à la file. |
| [FC-18](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-18-diagnostics-and-audit.md) · Diagnostic | Quel produit doit corriger ce constat ? | Relier la preuve à la version examinée et au rôle concerné. Revenir au même contrôle après correction. |
| [FC-19](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-19-offline-portability.md) · Hors ligne | Que puis-je utiliser avec la copie disponible ? | Indiquer la version vérifiée, les restrictions et le chemin de reprise si la copie est incomplète. |
| [FC-20](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-20-medical-domain.md) · Domaine médical | Quelle révision attend une revue habilitée ? | Reprendre dans l’épisode privé. Préserver l’historique et le caractère simulé du parcours étudié. |
| [FC-21](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-21-creative-assets.md) · Création | Puis-je inclure cette ressource dans cette activité ? | Présenter l’usage permis et la version. En cas de refus, revenir à l’emplacement à remplacer. |
| [FC-22](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-22-public-presence.md) · Site public | Quelle projection le public verra-t-il ? | Prévisualiser le périmètre approuvé. Vérifier la publication séparément et garder une voie de correction. |
| [FC-23](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-23-external-interop.md) · Échange | Le destinataire a-t-il accepté ma demande ? | Rattacher le reçu au bon envoi. Si l’effet est inconnu, vérifier avant de répéter. |
| [FC-24](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/target/functional-chains/chains/FC-24-operations-and-recovery.md) · Reprise | Quelles personnes attendent encore une suite ? | Après rétablissement du service, rapprocher les cas ouverts, attribuer les anomalies et vérifier les résultats. |

> **Règle de composition**  
> Ces 24 capacités se combinent. Elles ne justifient pas 24 entrées de menu. La personne choisit une mission. Chaque étape révèle les outils et les passages nécessaires à cette mission.

---

## K10 · Consigne à donner à l’IA de kOA

**Commence par la personne et son travail. Identifie les sections à rapprocher et les décisions qui exigent un détour. Applique ensuite les codex d’interface et d’ingénierie.**

### Instruction réutilisable

> Applique le Codex des flux de travail à [mission kOA]. Lis C0 et repère dans Graph la ligne principale, les branches et les preuves. Choisis un scénario Mosaic pertinent ou déclare ton cas fictif. Vérifie la version et le code du produit responsable. Dessine le trajet normal et sa reprise après un imprévu. Précise ce qui reste valable, qui reprend quoi et à quelle condition. Compare deux aménagements. Privilégie celui qui préserve les contrôles et évite les recherches répétées. Sépare prévu, observé, testé et inconnu.

### Une ligne à produire pour chaque passage

| Champ | Ce qu’il faut préciser |
| --- | --- |
| Départ | Rôle, intention, section, contexte, objet et révision réellement choisis. |
| Geste | Ce que promet l’action, ce qu’elle modifie et ce qu’elle laisse intact. |
| Arrivée | Vérifier la fiche active, la version, les droits et la suite proposée. Un filtre seul ne garantit pas la sélection. |
| Attente | Dernier fait confirmé, prochaine obligation, responsable et recours en cas de silence. |
| Retour | Emplacement d’origine, état de la file, éléments à reprendre et changements depuis le départ. |
| Épreuve | Cas normal, autre profil, donnée corrigée, interruption, indisponibilité et preuve de sortie. |

### Contraintes de composition

Réutiliser les autorités prévues par [C0](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/AGENTS.md). Orgo porte les tâches opérationnelles. Chaque produit conserve ses actes et ses autorisations. Koali Spaces reste facultatif. [Facet](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem/blob/67f1d52fa8e0076281f4018c488d077e0c9c34ed/docs/inventory/FACET_DESIGN_AUTHORITY.md) assure la cohérence visuelle. Cette fiche sert à la conception et aux essais, sans ajouter de registre d’exécution.

> **Pour valider le parcours**  
> Faire rejouer G03 ou K03 à deux personnes sans indiquer les menus. Mesurer les recherches de dossier, retours à l’accueil imposés, relances manuelles et temps jusqu’à la première action correcte. Rejeter toute confusion de dossier, de droit ou de résultat. Les gains restent à mesurer.
