16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Round 3 validation — 14 December 2026

Local branch: `codex/round3-commitments`. Base: `1e122b8`. This report covers an unreleased local guest build, not deployment, hosted AI availability, CI/container execution or a guaranteed judge score. No new infrastructure, account, database, runtime dependency or pricing engine was introduced.

## Complete regression run

Baseline before edits: **154 passed**, 139.92 seconds, with `BRIEFREADY_E2E=1`. JUnit: `test-results/round3-baseline.xml`.

After the final changes: **211 passed, 0 failures, 0 errors, 0 skipped** (128 backend/configuration/scenario and 83 Chromium cases; JUnit elapsed 237.489s). All **154 original cases** remain present and passing; **57 new cases** were added. Code/tests verified at `bb4765e`; the following delivery commit updates documentation only. JUnit: `test-results/round3-final.xml`. The complete named case ledger is [ROUND3_TEST_CASES.csv](ROUND3_TEST_CASES.csv).

Command, from BriefReady_MVP in PowerShell:

```powershell
$env:BRIEFREADY_E2E = '1'
$env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\lenovo\AppData\Local\ms-playwright'
..\.venv2\Scripts\python.exe -m pytest -q --tb=short --junitxml=test-results/round3-final.xml
```

The suite disables live provider use. The existing Starlette/HTTPX test-client deprecation warning is a dependency warning, not an inference result. Fresh machines need the pinned development requirements and Chromium. The browser fixtures launch isolated guest contexts and assert no page script errors.

## Delivered acceptance evidence

| Area | Expected / verified behaviour | Tests |
| --- | --- | --- |
| Stable identity | Same logical ID through edits/removal/re-addition/reload; distinct custom keys remain distinct | round3 browser identity cases; existing reviewed custom-link flow |
| Source integrity | Exact original text and independent answers; emoji/combining-mark code-point highlighting; HTML remains text | round3 highlight/lineage cases; existing source/answer/XSS cases |
| Clarification | Hand-calculated entropy agrees; labelled assumptions; reviewed conditional branches; no approval/price effect | information-gain, probabilistic-review and synthetic project cases |
| Abstention / fallback | Other/undecided persists; unsupported/invalid priors fall back; conflicts stay Unclear; override/defer and reload work | undecided/priors/unknown-domain cases |
| Active versus historical | Archived answers remain in the brief/history, leave inactive graph paths, and do not constrain a new branch; observed payment source keeps its questions | reopened-parent and explicit-source planner regressions |
| Temporal chain | Canonical order/type vectors match independent Python hashlib SHA-256; separate source/answer/review/approval/supersession links | vector and temporal UI cases |
| Adversarial evidence | Alter/delete/reorder/schema/malformed/state changes detected; first broken event reported | parameterised temporal attacks, precise-event case |
| External checkpoint | Full rewrite and consistent truncation can pass without a head, fail against an absent original head; ancestor extensions explicitly labelled | temporal attacks and ancestor-checkpoint case |
| Recovery / persistence | Legacy past labelled unverified; corrupt raw export preserved exactly; stale-tab writes blocked; failed save cannot create an in-memory agreement | legacy/recovery/quota cases and existing storage tests |
| Cumulative scope | Unique net counts reconcile across reversals/re-additions, wording/quantity changes and version transitions | cumulative identity and 5→8→10 cases |
| Pending isolation | Tentative/duplicate/conflicting requests stay Unclear; defects/rejection do not alter scope; edited comparisons stale | projection, stale/rejection and multi-version UI cases |
| Downstream impact | Sorted shortest paths terminate on cycles; exclusions/unresolved intermediate features stop expansion; old/new rule packs retained correctly | cycle/diamond and removed-root rule-pack cases |
| Commercial controls | Views/answers never select charges or approve; existing fixed/hourly/discount/revision/duplicate/replay guards and Decimal results retained | existing price and approval cases plus round3 isolation flows |
| Usability | New controls work by keyboard, at 375px and reduced motion, with no horizontal overflow/script errors in tested journeys | round3 mobile case and existing responsive/motion/contrast/graph cases |

## Measured result and limitations

The eight developer-authored synthetic domain projects ask **22 questions versus 24 in the frozen Round 2 implementation**, and 36 in an additional exhaustive domain pool. Both algorithms cover all **22 declared critical decisions** with zero missed decisions. The adaptive queue has zero irrelevant questions; Round 2 has two for enquiry-only booking. The old `rebuildReviewedGraph` function is copied verbatim from commit `1e122b8` into the test-only reference fixture. The test supplies controlled manual status/exclusion review for the same answers, and stops when each domain queue closes. Business questions outside the models are excluded from both counts. Generated detail: `test-results/clarification-evaluation.json`.

This is a deterministic code/fixture comparison, not an independent held-out dataset, real-user savings, free-text interpretation accuracy or general superiority. Expert priors have no independent calibration score. See CLARIFICATION_METHOD.md for the per-project table and controlled answer-mapping limits.

Focused verification found two test-harness issues (Windows-unsafe parameter screenshot names and an incorrectly installed quota-failure stub); both were corrected without weakening product assertions. Visual review also found inactive answered branches still connected in the graph. That product inconsistency was fixed, and a regression also preserves independent observed payment questions. The interrupted pre-fix run is not counted as final. A subsequent 210-case run passed; a new quota test then reproduced an overstated legacy-migration success warning. It was corrected to say the migration is temporary when persistence fails; the expanded suite is the final acceptance run.

## What remains weak

- Limited curated extraction/matching and dependency coverage; uncertain requests still require human review. Modified counts describe wording/criteria, not measured semantic effort or causal impact.
- Priors are assumptions over a small model, not learned or independently calibrated probabilities. Independent client projects and user feedback remain unmeasured.
- Browser-local persistence has quota/device/privacy limits. A rewritten chain needs an external head to detect; an anchored ancestor verifies its prefix, while later events remain locally consistent until a newer checkpoint is retained. No client authentication, trusted time or legal proof.
- No independent multi-browser accessibility/load certification, new production abuse protection or new-branch hosted/CI/container verification. Public deployment and credentials were left untouched.

Repeat the concrete journeys in [ROUND3_DEMO.md](ROUND3_DEMO.md). Passing regression cases establishes those specified behaviours, not a 90+/100 judge outcome.
