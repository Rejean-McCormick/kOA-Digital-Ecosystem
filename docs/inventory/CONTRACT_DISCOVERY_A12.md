# A12 — Découverte contractuelle / Contract discovery

**Autorité** : C0 coordonne le registre, IK possède les protocoles transversaux
internes, Daat les protocoles d’intégration externe, les propriétaires métier
et plateforme leurs propres contrats. ADR-0010 reste applicable. Aucun transfert
d’autorité ni changement de version produit. Les 33 entrées A11 restent intactes.

## Déclaration propriétaire

Un propriétaire peut fournir `contracts/contract-catalog.v1.json` dans son
checkout enregistré. Le format A11 `koa.owner-contract-catalog.v1` reste
compatible; `contracts/contract-catalog.a11.json` est le repli existant. Le fichier
`owner-contract-catalog.v1.schema.json` documente la forme commune. Les fichiers
réels, SHA-256 exacts, relations de copie et manifeste de pin, chemins sûrs,
collisions et autorités doivent aussi être vérifiés par kOADiag; le schéma JSON
seul ne suffit pas. Une version inconnue est `null`. Aucun identifiant externe
n'est automatiquement associé à un dépôt. C0 `contract-discovery-policy.v1.json`
définit les autorités de protocole et identifie UCKK comme participant logique,
non comme un dépôt Git unique. Les autres identités restent ouvertes à revue.

## Revue C0

1. Dans kOADiag, Contrats C0 → Découverte et matrice A12. Observer tous les dépôts
   enregistrés, examiner la couverture, les fichiers candidats et les déclarations.
2. Les fichiers découverts ne constituent pas une preuve d’autorité. Seuls les
   exports propriétaires déclarés, vérifiés et sans conflit génèrent NEW_REVIEW
   ou CHANGE_REVIEW. Un retrait est toujours une revue, jamais une suppression.
3. Sélectionner les lignes à revoir puis Préparer proposition C0 (sélection).
   La proposition privée inclut le SHA-256 de base C0, le SHA-256 de politique,
   les identifiants choisis et le registre candidat. Les octets et propositions
   sont relus; si la source a changé, l'opération est refusée.
4. Le propriétaire et C0 doivent revoir l’autorité, le versionnement, les
   obligations et preuves positives/négatives avant adoption. A12 ne modifie
   pas automatiquement `contract-registry.v1.json`. Conserver les révisions et
   décisions historiques. Le dossier ne constitue pas un commit ni une release.

## Matrice et couverture

La matrice représente les rôles OWNER/SOURCE/TARGET/COPY des références C0
existantes, par famille et version, distincts des dépendances logicielles. Un
profil INDEXED ne prouve pas le déploiement ou l’adoption. Les propositions
non adoptées sont affichées séparément. Un rapprochement historique exact
exige la paire déclarée et le nom/version du profil; une paire seule n'est
qu'une suggestion. Les flux rejetés ne sont pas réactivés. UCKK reste logique,
les liens non résolus restent inconnus. Les décisions historiques ne changent pas.

La recherche est bornée à des noms de descripteurs (JSON Schema, OpenAPI,
AsyncAPI, profils, protobuf/Avro et manifestes contractuels). Les versions sont
lues uniquement dans des champs explicites de JSON; YAML et autres formats
restent sans version déduite. Les répertoires techniques, sauvegardes, archives,
tests, exemples et dépôts imbriqués sont écartés; limites et lacunes restent
visibles. Aucun crawl réseau, aucune exécution de code propriétaire. Les
fichiers candidats ne sont jamais présumés canoniques.

## Preuves et observatoire

Le dossier et les mandats IA génériques restent privés dans kOADiag. Ils
énumèrent les sources, empreintes et demandes de tests natifs. Ils ne valident
pas les preuves signées de DaAT_Diag ni d’autres diagnostics spécialisés:
l’authentification, les ancrages de confiance et l’import d’attestations restent
un chantier séparé. A7 et les diagnostics propriétaires restent inchangés.
Le transfert A12 nécessite un consentement distinct A9/A11; seules les
métadonnées passent à l’observatoire local. Aucun contenu de contrat, mandat,
publication Pages ou modification Git. Couverture PARTIAL, NOT_EVALUATED.
