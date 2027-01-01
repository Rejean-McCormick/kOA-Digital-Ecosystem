# kOA AI operations manual

Use this manual to find the owner, source and verification for work across kOA. [C0 repository instructions](../../AGENTS.md) govern coordination. Each owner repository governs its contracts, data, native tests and permissions. The [AI index](INDEX.md) links to specialized instructions and dated coordination records.

## Start a task

1. Identify the requested outcome and the affected repository, product or exchange. Use the [repository navigator](../guide/portfolio.md) to identify it and the [declared inventory](../inventory/README.md) to locate its checkout. Check the actual root, revision and pending changes before editing. A local snapshot can supply evidence about its own files. Record the limits of what can be verified about the checkout.
2. Read the owner’s `AGENTS.md` and its README or task guide, then inspect the implementation, contract and nearest test. If the owner has no agent file, start with the owner README and native sources. Preserve unrelated changes already in the worktree.
3. For an exchange, identify the producer, consumer, exact contract revision, profile and expected evidence. Use the [authority map](../2-Technical-Reference/10-system/authority-map.md) and [contract map](../2-Technical-Reference/40-integration/contract-map.md) for ownership. Interaction Kernel governs adopted internal exchanges. Daat handles external integrations under its owner contracts. C0 coordinates changes to the shared maps and portfolio.
4. Use the smallest owner-native check that covers the requested result. Inspect the command’s inputs and prerequisites in the active checkout. For documentation, verify destinations and generated views. For behavior, record the exact command, environment and outcome.

## Choose a route

| Task | Where to start | What to verify |
| --- | --- | --- |
| Find a product, interpret an owner boundary or change an interface | [Navigator](../guide/portfolio.md), [target interfaces](../target/BOUNDARIES.md), then the owner contract and consumer tests | The exact owner and adopted contract. Check the [status ledger](../status/current.md) before describing current operation. |
| Inspect an already running Koali workspace | [Read the workspace status](../guide/evidence-and-operations.md#read-the-workspace-status) | Inspect the status response body, timestamp and failing required probes before deciding whether anything needs to be started. |
| Start the integrated Windows workspace | [Koali startup and LevelUpDiag-Koali](../guide/evidence-and-operations.md#start-and-check-the-local-ecosystem) | Required probes, bootstrap receipt and the `koali-final` profile. Read the current run summary for coverage. |
| Operate one linked product | The [Koali Spaces owner README](https://github.com/Rejean-McCormick/Koali-Spaces#ecosystem-owner-contract-development), its `config/ecosystem.catalog.json` and the selected owner's `koali.integration.json` | Resolve the selected checkout and variant. The manifest defines launch and readiness. Find available business actions in the owner's implemented API or CLI and verify their permissions there. |
| Check Kor ↔ Orgo or Akor ↔ Orgo Worlds ↔ Orgo | [Kor coordination](../2-Technical-Reference/40-integration/kor-khorus-inkuisite/README.md), [education boundaries](../guide/learning-and-domains.md) and the owners’ guides | Kor’s authenticated `/health/orgo` is read-only. Akor’s `python -X utf8 -B run_akor.py --verify-tandem` is a synthetic offline review. Real comments, device push and classroom actions have their own owner checks. |
| Test a navigation or design rehearsal | [Wormhole, Workflow and OrKestra](../guide/workflow-and-navigation.md#verify-the-local-navigation-routes) | The selected decision, return context, mode and artifact. Autonomous HTML, installed HTTP and the complete Koali route provide different coverage. |
| Run targeted checks or an isolated Konnaxion ↔ Orgo scenario | [kOA-Diag operations](../inventory/KOADIAG_OPERATIONS.md) and [owner discovery](../inventory/CONTRACT_DISCOVERY_A12.md) | Review the native plan and prerequisites. For the isolated transaction, confirm the test World, data targets and routes before following the owner kit. |
| Work on languages, knowledge or publication | [Linguistic agent routes](SENTIENT_LINGUISTIC_NAVIGATION.md) and [knowledge and language guide](../guide/knowledge-and-language.md) | The adopted owner profile, source and scope. Keep linguistic review, publication and activation tied to their own decisions. |
| Prepare deployment or update the wiki | [Linux tandem acceptance gates](../2-Technical-Reference/40-integration/tandem-vps-capsule-agent/acceptance.md) or [C0 wiki maintenance](../wiki/README.md#repeatable-offline-update) | The selected artifact, profile and acceptance evidence. For wiki changes, compare the generated pages against the actual local wiki checkout. |

## Follow an owner operation

1. Start from the requested action. Find the exact CLI command or HTTP method and route in the active checkout. Confirm the working directory or service address, the owner profile, the inputs and the expected output. Use the README and runbook for prerequisites and the nearest implementation or test to check that the interface is available at this revision.
2. Inspect current state before starting a process or changing data. For a Koali product, read the reported variant, process state and required probes, then follow the native checks for the affected owner. For a headless service, use its documented probes or API. For a browser workflow, use the documented route and verify the selected record or scenario in the UI.
3. Choose a read-only request, a simulation or an isolated native check when it answers the question. Confirm the target and existing permissions before a business write, a migration, a remote call or a release action. Use the owner's procedure for any approval and report the exact effect observed.

When maintaining an owner `AGENTS.md` or AI index, link the current launch and check procedures directly. For each common task, make its prerequisites, expected success or failure signal, and effects discoverable through existing owner documentation. Link the implemented interface and its test from the task entry if the command may drift across versions.

## Match the check to its effects

- Ordinary source inspection, local validators and tests confined to fixtures can be part of authorized work. Follow the owner’s prerequisites and check that the command stays within the requested scope. For a requested startup, use the owner launcher and its documented profile.
- Confirm authority and targets before actions that write shared data, migrate a database, transfer a private report, publish or activate a release. Check who owns the action, which data is affected and which approvals the owner requires. Use isolated synthetic data for transaction tests.
- For the Kor comment and receipt E2E, read Orgo’s `validation/kor-orgo-konvergence/README.md` and pass `-OrgoUrl` explicitly for the disposable owner instance. The runner can write a comment and a receipt even when `-SkipSeed` is set. Independently verify that the URL resolves to the intended test service before execution.
- For Konnaxion ↔ Orgo Fakeplant, select the actual isolated profile in kOA-Diag and follow its preflight and attestation. The [dated local evidence](../status/current.md#local-ecosystem-evidence--30-december-2026) can guide reproduction. A new run needs its own receipt.
- Review what will be shared. Keep private content, credentials, raw owner evidence and backup data within their permitted scope. Preserve the distinction between a local edit, a generated mirror, a published revision and a release admission.

## Record results for the next person or agent

Record the requested outcome, affected owners, checked-out revisions or snapshot identifiers, and changed files. For each check, include the relevant contract or artifact, the profile, the command and the observed result or report. Call out steps that could not run and any remaining owner decision. Use the [status ledger](../status/current.md) when updating a C0 maturity claim. Its target, local, qualified and production evidence have distinct scopes.

## Verify changes in C0

Read the [repository verification rules](../../AGENTS.md) and use the existing CI commands for the relevant scope. From the C0 checkout, the following checks cover coordination, the generated repository navigator, the canonical wiki inputs and the local tests.

```powershell
python -X utf8 -B scripts/validate_c0_coordination.py
python -X utf8 -B scripts/render_ecosystem_guide.py --check
python -X utf8 -B scripts/render_target_wiki.py --validate
python -X utf8 -B -m unittest discover -s tests -q
```

When a mirrored page changes, follow the [wiki maintenance guide](../wiki/README.md#repeatable-offline-update) to write and check the generated pages in the independent wiki checkout. For specialist authoring, see the [AI navigation index](INDEX.md).
