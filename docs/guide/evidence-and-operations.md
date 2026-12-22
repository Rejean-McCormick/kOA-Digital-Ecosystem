# Evidence, diagnostics and documentation operations

**Scope:** FC-18 and FC-24. The ecosystem uses owner-native diagnostics and explicit, independently scoped evidence. C0's role is coordination and safe discovery, not a new examiner or Git publisher.

## Three different questions

| Tool | Question | What it does not do |
|---|---|---|
| [kOA Doc Server](https://github.com/Rejean-McCormick/kOA-Doc-Server) | What local documentation, related wiki and exact source can I inspect? | A catalogue or archive does not qualify its content, establish Git HEAD, or authorize code capture |
| [kOADiag](https://github.com/Rejean-McCormick/kOADiag) | Which owner boundary, declared service or contract requires investigation; what native evidence exists? | Cannot replace owner examiners, certify a product, activate an integration, or publish |
| [GitHub Audit](https://github.com/Rejean-McCormick/kOA-Digital-Ecosystem-GitHub-Audit) | What static/local code observations and independent remote metadata are recorded, and what approved aggregate may be shown? | Local imports and GitHub observations are not proof of product qualification or permission to disclose private evidence |

The [public audit dashboard](https://rejean-mccormick.github.io/kOA-Digital-Ecosystem-GitHub-Audit/) is a read-oriented publication surface separate from private campaign data. The Doc Server 1.4.5 captured README describes distinct validated code/documentary scopes; the kOADiag 6.0.3 README stabilizes A19.2 and suspends A20; Audit 0.22.0 describes redacted import of completed campaigns without executing tests. These are documentary owner observations, not C0 test results.

## Preserve the honest evidence ladder

| Evidence | Establishes | Does not establish |
|---|---|---|
| Catalogue / owner documentation | declared role, source and intended contract | existence of runtime or permission |
| Snapshot and digest | exact supplied bytes | live owner HEAD, available service or source truth |
| GitHub metadata/file at known revision | observed remote identity and byte scope | local origin, equivalence of a ZIP, deployed runtime |
| Unit test / native local diagnostic | named behavior in its recorded environment | independent bilateral qualification |
| Independent qualification / receipt | agreed exact artifact, profile, gate and scope | unrelated host/contract, release grant or clinical use |
| Authorized immutable release and host observation | scoped deployment/activation evidence | all products or future revisions |

Keep `PROPOSED`, `OBSERVED_SNAPSHOT`, `DOCUMENTED`, `USER_DECIDED`, `BLOCKED`, `UNKNOWN` and the exact owner-defined qualification states separate. The [contract catalogue](../inventory/CONTRACT_REGISTRY_A11.md), [discovery policy](../inventory/CONTRACT_DISCOVERY_A12.md) and [acceptance rules](../target/functional-chains/06-qualification-and-acceptance.md) are the formal reference.

## How to use the tools in a real investigation

1. Establish which product owns the question, then use its own README, current AI usage guide or diagnostic. Use Doc Server to discover exact documents and source roots; a wiki clone has a separate origin.
2. State which source version, artifact, profile, role, permissions and proof are needed. Keep data/secret/routing exclusions intact.
3. Reuse available receipts and reports before running a narrowly selected native check. Do not promote local success automatically or execute an arbitrary campaign.
4. Record PASS, FAIL, BLOCKED or NOT_EVALUATED with the evidence and owner. A missing dependency or source may be blocked; it is not a failed or successful deployment.
5. Only disclose reviewed evidence, use approved aggregate audit surfaces, and leave commits, GitSink execution, release, activation and qualification subject to their respective owner gates.

Native independent examiners include KristalDiag, KonnaxionDiag, the product-specific LevelUpDiag suites, KorDiag, KeyFlow-Diag and Klinik-Pathos-Diag. Keep their scopes separate; the local navigation diagnostic is not Kristal C1. See [the companion tooling map](../inventory/ECOSYSTEM_TOOLING.md), [kOADiag runbook](../inventory/KOADIAG_OPERATIONS.md), [GitHub Audit evidence](../inventory/GITHUB_AUDIT.md) and [Kristal diagnostics](../inventory/KRISTAL_DIAGNOSTICS.md).

## Documentary export for AI-assisted work

The 21 December corpus is useful for discovering owner declarations, not copying the entire corpus into a public repository. Its manifest was verified for **all 7,657 listed files**; its status remains PARTIAL. Some registered repos are absent from its project selection, some catalogue rows are documentary-only, and 138 files were skipped, including 135 security exclusions. Do not reconstruct redactions or conflate manifest integrity with accuracy or qualification.

Use [the dated landscape and source ledger](current-landscape.md) for the comparison. A fresh installed Doc Server audit is still required to verify code/documentary root coverage after the C0 inventory change.
