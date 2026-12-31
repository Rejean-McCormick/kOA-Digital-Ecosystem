<!-- koa-multilingual-v6-20261129:begin -->
> **Référence de développement multilingue :** [Architecture multilingue du dépôt](../../../MULTILINGUE_ARCHITECTURE.md). Elle décrit le fonctionnement cible achevé et prévaut sur les anciennes orientations linguistiques. Les [adaptations et vérifications du code](../../../CODE_A_METTRE_A_JOUR_MULTILINGUE.md) sont suivies séparément. Les états de version, preuves historiques, verrous et contrats d’exécution propriétaires restent inchangés.
<!-- koa-multilingual-v6-20261129:end -->

# Language scope and capability matrix

## Official practical support — 20 languages

This is the scope adopted for the WordBench/Defluens practical profile, its 15 intents, and the corresponding SemantiK/Spek workflow. GF WordBench owns the practical list in `pilots/practical_generation_v1/language_catalog.json`. The SemantiK command `defluens-practical-catalog` lists the corresponding RuntimeSet profiles.

| Language | Locale | GF |
|---|---|---|
| English | `en` | `Eng` |
| French | `fr` | `Fre` |
| Spanish | `es` | `Spa` |
| German | `de` | `Ger` |
| Dutch | `nl` | `Dut` |
| Swedish | `sv` | `Swe` |
| Danish | `da` | `Dan` |
| Norwegian Bokmål | `nb` | `Nor` |
| Norwegian Nynorsk | `nn` | `Nno` |
| Finnish | `fi` | `Fin` |
| Estonian | `et` | `Est` |
| Afrikaans | `af` | `Afr` |
| Italian | `it` | `Ita` |
| Portuguese | `pt` | `Por` |
| Croatian | `hr` | `Hrv` |
| Russian | `ru` | `Rus` |
| Modern Greek | `el` | `Gre` |
| Catalan | `ca` | `Cat` |
| Interlingua | `ia` | `Ina` |
| Romanian | `ro` | `Ron` |

| Owner surface | Scope and evidence |
|---|---|
| GF WordBench and Defluens | Official practical campaign. The 31 December 2026 WordBench qualification recorded 300/300 exact results with assisted linguistic review. |
| GF Observatory and diK | 260/260 practical lexical checks. Thirteen exact V5.7 locales and seven scoped local supplements (`nb`, `hr`, `ru`, `el`, `ca`, `ia`, `ro`). The historical diK locale `no` is a separate entry. |
| SemantiK Architect, Phrase Ops and Spek | One `defluens-practical-<locale>-1` profile per locale. Phrase Ops exposes the scope in **Defluens pratique · 20 langues** with a check for the selected local RuntimeSet. In Spek, **Langues du profil pratique…** opens **Composition récursive privée**. The native replay produced 300/300 private GF → SemantiK → Spek results. |
| Runtime Orchestrator | 20/20 plans validated. The measured local installation had zero active practical profiles. Check the exact locale/profile with `inspect-profile` before using an installed RuntimeSet. |

Named linguistic review, release, activation and editorial publication retain their owner gates. [Current ecosystem status](../../../status/current.md#official-practical-language-support--31-december-2026)

## Historical capability matrix — November 2026

The following observations are time-scoped to the November snapshot. The wider lexical design is documented in the [target language architecture](ARCHITECTURE_CIBLE_LANGUES_2026-11-28.md).

**DOCUMENTED, not a language certification register.** Scope membership is not capability proof. `outside_scope` and `outside_target` are not claims that a language is unsupported everywhere. Unknown is not false. The 25-code union is only the union of documented pilot/focus/active16 scopes, not the complete RGL. The Compendium's 15 model profiles describe engineering examples, not production support.

- Wordbench practical20: 14 focus languages plus Sqi Cze Pol Rus Hrv Gre (diagnostic selection); 15 probes each, 300 potential probes. The 14 focus languages reportedly produced 15 candidate outputs each on 3 November, not reviewed golds.
- Observatory: the same 14-language practical pilot intake, 210 candidates; no canonical release admission inferred.
- diK: 13 target locales, historical `no` retained; the GF `Nor` row is an orientation association only, not an approved locale mapping (`no`/`nb` must not be substituted).
- Phrase Ops active16: policy 128 technical probes, 121 advertised, 7 disabled. No fresh execution or per-language linguistic review established here.
- Defluens: 28 automated FR/EN candidates, 14 parity pairs, zero human linguistic reviews in the reported 5 November run; no release or activation reported for that run.
- Spek: FR/EN/IT fixture output, not certified SA output or publication permission.

| GF code | WB20 | WB focus / Observatory | diK target | Phrase Ops16 | Defluens FR/EN | Spek fixture |
|---|---|---|---|---|---|---|
| Afr | yes | candidate / intake | af | — | — | — |
| Cat | — | — | — | yes | — | — |
| Cze | yes | — | — | — | — | — |
| Dan | yes | candidate / intake | da | yes | — | — |
| Dut | yes | candidate / intake | nl | yes | — | — |
| Eng | yes | candidate / intake | en | yes | candidate | fixture |
| Est | yes | candidate / intake | et | yes | — | — |
| Fin | yes | candidate / intake | fi | yes | — | — |
| Fre | yes | candidate / intake | fr | yes | candidate | fixture |
| Ger | yes | candidate / intake | de | — | — | — |
| Gre | yes | — | — | — | — | — |
| Hin | — | — | — | yes | — | — |
| Hrv | yes | — | — | — | — | — |
| Ita | yes | candidate / intake | it | yes | — | fixture |
| Jpn | — | — | — | yes | — | — |
| Nno | yes | candidate / intake | nn | — | — | — |
| Nor | yes | candidate / intake | historical_no | yes | — | — |
| Pol | yes | — | — | — | — | — |
| Por | yes | candidate / intake | pt | yes | — | — |
| Rus | yes | — | — | — | — | — |
| Spa | yes | candidate / intake | es | yes | — | — |
| Sqi | yes | — | — | — | — | — |
| Swe | yes | candidate / intake | sv | yes | — | — |
| Tha | — | — | — | yes | — | — |
| Urd | — | — | — | yes | — | — |

The [CSV](languages.csv) also separates grammar evidence, lexical coverage, human review, activation and publication. Sqi has a specific historical compile/scenario checkpoint. Other per-language grammar census, approved lexical coverage, human review and active RuntimeSet are not established by this corpus. No row is marked certified. Owner exact language mapping and current runtime must be checked before use.
