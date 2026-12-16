Historical archive: superseded by source 0.5.2; see ../../README.md. All hosted versions, timings and pass/fail observations below are dated historical evidence only, never the hosted version at current review time. Check live /openapi.json info.version yourself after manual deployment. This archive does not claim green CI or independent human validation.

# Judge journey 0.5.1 — 16 December 2026

Fresh full local run: **272/272 passed, zero failures/errors/skips (JUnit 690.04s; BRIEFREADY_E2E=1)**. The unchanged baseline was **258/258** (pytest 485.11s). All 258 baseline test IDs remain present and pass; 14 new Playwright cases cover exact intake, seven-step navigation, action isolation, progress persistence without workspace writes, hide/restart, replacement cancellation, stale-quote protection, storage failure, actionable empty states, keyboard focus, mobile touch/overflow, all six theme contrasts and reduced motion. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/judge-final.xml`; baseline: `test-results/judge-baseline.xml`. **CI not checked by this task.**

`tests/test_judge_journey.py::test_real_detailed_example_full_explicit_journey_and_observed_output` runs the exact original/change messages through the real local app with use_ai=false, and walks explicit baseline, classification, quotation, approval, verification, copy-head and drift-tab actions. It observes 3 Confirmed / 5 Unclear / 7 Missing, scenario alternatives, and six initially unresolved proposals. Saved/exported chain heads agree and guide progress never enters the workspace. The synthetic manual review choices and their limits are in [the demo](../docs/DEMO_SCRIPT.md) and [validation](JUDGE_JOURNEY_VALIDATION.md).

Six core JavaScript files were compared with 59ff2ba and remain unchanged, including the original sample handler/text/rates. app.py differs only in version metadata; the frozen evaluation metadata fingerprint is updated accordingly without changing any case, label, rule, prior or historical result. The existing release checker now expects 0.5.1. Pattern-based secret scan passed; it is not an exhaustive guarantee. The post-push OpenAPI watch reports deployment separately; preceding hosted 0.5.0 evidence below is historical, not a claim that hosted 0.5.1 or its UI has been checked.

No independent human validation has been supplied. Team contributions, owned/dated roadmap, label review and outside testers remain TO BE CONFIRMED. Every existing trust, calibration, coverage, Docker and scripted-Chromium limit remains applicable.

---

**Historical 0.5.0 release evidence below.**

# Latest hosted 0.5.0 release truth

Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation.

Last complete local preflight: **258/258 passed**, zero failures/errors/skips (pytest **410.10s**, one existing dependency warning). That is retained evidence from the preceding release task; the full suite was not rerun for this documentation-only update. Application and test files remain unchanged.

Historical release watch: the earlier 15-minute watch observed a healthy 0.4.0 service and no rollback was used. The fresh 0.5.0 observation above supersedes that earlier pending/unverified hosted-version status; it does not rewrite the earlier observation.

Team contributions, roadmap items/owners/dates, label review and outside testers remain **TO BE CONFIRMED**. No independent human validation is recorded yet. The user did not supply a selected CI result; no CI result was read by this task. The deployed application Git SHA, live Gemini inference, broad hosted UI behaviour and production load were not checked.

---

**Historical release records below:** their 0.4.0/pending observations were true at the recorded times; the current hosted-version result is the 0.5.0 PASS snapshot above.

# Final release preflight and hosted observations

Local main/source version is **0.5.0**. The full preflight suite passed **258/258**, zero failures/errors/skips (pytest **410.10s**, one existing dependency warning). The first non-force push of **2f31ae0** to origin/main succeeded. Observed at **2026-12-16T14:29:45.922281+00:00** after the **15.0-minute** release watch: health **PASS**; hosted version **0.4.0**; version 0.5.0 **FAIL**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** The healthy older service did not meet the rollback condition; **rollback was not used**. Hosted 0.5.0 remains unverified; source publication is not runtime deployment.

Preflight JUnit: test-results/release-freeze-final.xml; JUnit elapsed **409.926s**. There were **258 passed, 0 failures, 0 errors, 0 skipped**. No application, ranking, chain, drift, pricing or test file changed. The original 258-case ledger remains the same set of tests; this is the fresh release-preflight result, not CI. No current hosted Gemini inference or full hosted UI verification was performed.

Team contributions, roadmap, label review and outside testers remain **TO BE CONFIRMED**. No independent human validation is recorded yet. The supplied live URL is https://briefready-mvp.onrender.com. The failed 0.5.0 version check is a deployment blocker; the healthy older service did not trigger rollback. The documentation freeze commit is a separate authorised push, not a retry of the first source push.

---

**Historical records below:** earlier documentation passes did not publish or contact production; the final release observations above supersede those earlier status fields without rewriting their dated evidence.

# Task 7 - documentation and release-truth verification

16 December 2026: **258 passed, 0 failures, 0 errors, 0 skipped**, with BRIEFREADY_E2E=1. Pytest **364.20s**; JUnit **364.019s**, test-results/docs-truth-final.xml. All 258 test names/variants match the preceding release run. One existing Starlette/HTTPX deprecation warning remains. No application, ranking, prior, chain, drift, pricing, evaluation-case, deployment configuration or test file changed.

[TEST_CASE_RESULTS.md](TEST_CASE_RESULTS.md) now lists all 258 actual cases and source contracts. Its old 154-case ledger is preserved under a historical banner; the 130-case records below are historical. Neither is presented as the current total. The [17-item disposition](../docs/DOCS_TRUTH_PASS.md) distinguishes corrected living claims from preserved historical sources.

Team names/actual contributions, roadmap items/owners/dates, label review details, outside tester details, **CI result for 0.5.0** and **live URL check** remain **TO BE CONFIRMED** because no completed values were supplied. Local tests do not fill those human or remote fields. The user-supplied Claude/Codex/Gemini assistance disclosure is in CONTRIBUTIONS.md and README.md. No production probe, push, merge or deploy occurred in this task.

The [updated handoff](../docs/FINAL_HANDOFF.md) and [PDF](../docs/FINAL_HANDOFF.pdf) describe all three improvements as implemented with the eight limits. The PDF was exported using the already installed hidden Word workflow, rendered with Poppler and visually inspected on all four pages. Text checks confirm the key version/counts, before/after figures, AI disclosure and TO BE CONFIRMED fields. Inherited personal author metadata is omitted. No new tooling was installed.

---

16 December 2026 - **Historical: superseded by 0.5.0, see README**. The dated earlier reports below are preserved as historical evidence, not current remote CI, hosted version or human validation.

# Task 6 — 0.5.0 local release preparation

16 December 2026: **258 passed, 0 failures, 0 errors, 0 skipped** with `BRIEFREADY_E2E=1` (pytest **336.59s**, JUnit **336.393s**, `test-results/release-final.xml`). All **242 baseline cases** remain present and passing, plus **16 new checks**. One existing Starlette/HTTPX deprecation warning remains. Focused policy and release checks also passed; the incomplete first full release run was stopped for the checksum newline fix and is not counted as acceptance.

All three new enquiry-availability regression projects pass, along with a confirmation-without-answer negative case. The release CLI checks health, actual OpenAPI 0.5.0 and one grounded rules-only analysis, with success/failure and local-server coverage. Deployment contracts/pins match actual files, and the redacted repository/reachable-history scan is clean; .env is ignored/untracked. Git is not shallow. Docker engine is unavailable, so no container build/run or remote CI is claimed.

Original held-out new-arm results are retained: **46 / 23 / 8 → 48 / 22 / 9** (questions / missed / labelled errors). The fix restores the availability decision but adds two questions and one labelled error; no original label or case changed. The held-out set informed the fix and is no longer clean. See [release validation](RELEASE_VALIDATION.md), [comparison](../evaluation/RESULTS.md) and [owner release/rollback checklist](../docs/RELEASE_CHECKLIST.md). Local main merge was clean and both 1e122b8 and 1fdb6bf are ancestors. No push, deploy or production check.

---

# Task 5 — visible drift and accessibility

16 December 2026: **242 passed, 0 failures, 0 errors, 0 skipped** with `BRIEFREADY_E2E=1` (pytest 472.63s; JUnit 472.360s). All **231 baseline cases** remain present and passing, plus **11 new checks** for tabs, reversal/reload, pending/rejection isolation, five-second notice success/failure, and six palette/theme accessibility combinations. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/visible-final.xml`.

See [validation and limits](VISIBLE_GAPS_VALIDATION.md), [three-minute demo](../docs/DEMO_SCRIPT.md) and [known availability limitation](../evaluation/KNOWN_LIMITATION.md). No ranking, priors, chain, pricing or core app sources changed; original held-out results and fingerprints remain unchanged. Local Chromium checks do not establish full accessibility conformance or a judge score. No push, merge or deployment.

---

# Task 4 — offline clarification evaluation

Task 4 full suite: **231 passed, 0 failures, 0 errors, 0 skipped** (JUnit 341.104s). All 230 baseline cases remain present and passing, plus one subprocess evaluation/split-isolation test. Baseline before the task: 230 passed in 301.34s. One existing Starlette/HTTPX deprecation warning remains.

See [evaluation/RESULTS.md](../evaluation/RESULTS.md) for the 16/16 split, controlled method and limits, and [evaluation/VALIDATION.md](../evaluation/VALIDATION.md) for test/freeze evidence. Held-out old/new outcomes are 50/46 questions, 22/23 missed decisions and 10/8 labelled errors; matched full-critical-coverage prefix counts are 30/30. Tests passing do not make this a blanket product improvement. Product logic is unchanged.

---

# Task 3 — verified workspace import

Final full suite: **230 passed, 0 failures, 0 errors, 0 skipped** (JUnit 318.174s), including all **211 baseline cases and 19 new import/vector cases**. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/import-final.xml`. All prior cases are present and passing; no existing assertions were removed.

See [WORKSPACE_IMPORT_VALIDATION.md](WORKSPACE_IMPORT_VALIDATION.md) for the exact acceptance scope, refusal paths and limitations. No pricing engine, infrastructure, deployment or credentials changed. The earlier Round 3 results below remain historical snapshots.

---

# Round 3 local verification — 14 December 2026

After the final changes: **211 passed, 0 failures, 0 errors, 0 skipped** (128 backend/configuration/scenario and 83 Chromium cases; JUnit elapsed 237.489s). All **154 original cases** remain present and passing; **57 new cases** were added. Code/tests verified at `bb4765e`; the following delivery commit updates documentation only. JUnit: `test-results/round3-final.xml`. The complete named case ledger is [ROUND3_TEST_CASES.csv](ROUND3_TEST_CASES.csv).

The full suite ran with `BRIEFREADY_E2E=1` before and after implementation. One existing Starlette/HTTPX deprecation warning remains. Read [ROUND3_VALIDATION.md](ROUND3_VALIDATION.md) for methods, negative/adversarial cases, measured reference comparison and limits, and [ROUND3_DEMO.md](ROUND3_DEMO.md) for the expected end-to-end journeys. No new-branch deployment, hosted AI inference, CI/container run, independent accuracy or judge score is claimed. Public deployment and credentials were not changed. The local preview health and new asset return success; health does not verify inference.

---

# Local 0.4.1 candidate verification - not yet published

**154 passed, 0 failures, 0 errors, 0 skipped.** 121 backend/configuration/scenario and 33 Chromium cases. Run: 2026-12-10T05:11:54.787255+05:30; JUnit duration 141.308s. This local branch has not been pushed or deployed. The public 0.4.0 verification below remains separate.

New regressions cover explicit negative requests, preserved features, grounded member/card/page phrasings, additive/total/reduced/uncertain page counts, custom wording suggestions requiring explicit review, and actionable clarification. New browser checks verify multi-version page totals, candidate linking and reload, all expandable answers, and immediately readable source comparison. The latter test caught the existing higher-specificity fade rule before it was corrected; no assertion was weakened.

A developer-selected 14-case before/after regression comparison passed 2 cases on deployed source and 14 on the candidate. These cases were selected around observed failures and controls, not a blind evaluation; no general accuracy percentage is claimed. A fresh local Gemini probe returned success with three accepted rows, exact source quotes and preserved payment exclusion. Desktop/mobile screenshots were inspected, with no observed horizontal overflow or JavaScript errors.

See EVALUATION_UPGRADE.md, JUDGE_DEMO.md and the complete refreshed case ledger. The updated PDF is a review copy separating published and local features, not a submission or publication claim. No runtime dependency, hosting plan, environment variable or public release was changed by this local upgrade.

---

# Published 0.4.0 verification

Hosted verification, 10 December 2026: https://briefready-mvp.onrender.com. All 32 curated scenarios passed against the deployed API, alongside pricing/discount/defect/duplicate guards, validation, assets, anonymous repository access, the full Chromium sample through approval/reload, the 390px mobile graph, and separate guest-context isolation. No page errors were observed. After private server-key configuration, an actual hosted Gemini request succeeded with three accepted requirements, exact source quotations and the payment exclusion preserved; browser consent/AI analysis and the complete rules-based quote/approval/reload workflow passed independently. The first-load note is live and was checked at 390px and 1440px locally. These are synthetic checks, not an independent accuracy benchmark.

The public GitHub Python 3.11 Linux job also passed all 130 tests (71.07 seconds on its first run). The corrected Docker build/run/health job passed; the first attempt exposed a startup connection-reset race in the probe, fixed by retrying transient errors. See DEPLOYMENT.md for runtime source and hosting limitations.

**130 passed, 0 failures, 0 errors, 0 skipped.** 101 backend/configuration/scenario and 29 Chromium browser cases. Latest run: 2026-12-10T04:06:00.148422+05:30; wall time 118.79s, JUnit time 118.622s. Same Windows/Python 3.13.1 and pinned QA/application environment as the preceding run. Backend pricing/extraction logic was not changed for this design revision.

New coverage checks palette persistence/local font loading, three-module navigation, removed header motion button, curved-path selection/clear, keyboard camera movement and the source inspector. Existing full quotation, hourly/revision/discount, approval/rejection, source preservation, storage, responsive and security cases remain passing. The standalone synthetic sample reaches INR 46000, records approval and retains two versions after reload.

Base text contrast was measured in all three palettes, dark and light. Primary text ratios: 10.78-16.85; secondary: 5.14-9.63. This is a token check, not comprehensive accessibility certification. Six inspected captures cover all palette directions plus dark/light/mobile graph views; capture run reported no page errors or mobile overflow. The selected graph animation and reduced-motion behaviour have a separate runtime check. See DESIGN_REVISION.md and TEST_CASE_RESULTS.md.

During verification the palette event selector was corrected to avoid matching the HTML root. Scroll-aware graph tests now hover the visible canvas and retain movement assertions. Acceptance/evidence disclosures are targeted separately, and navigation helpers follow the new contextual steps. No assertion was weakened to hide a functional failure.

The public guest deployment and hosted checks supersede the earlier deployment hold and local Docker limitation. Independent usability, exhaustive accessibility and general semantic accuracy remain unverified. The previous 128-case report below is historical.

---

# Actual test report

Version 0.4.0, 10 December 2026. **Final result: 128 passed, 0 failures, 0 errors, 0 skipped.** 101 backend/configuration/scenario cases and 27 real Chromium browser tests. Latest run: 2026-12-10T03:35:12.276040+05:30. Pytest wall time 228.84s; JUnit time 228.645s. This is test-suite duration, not an app latency measurement.

Environment: Windows, Python 3.13.1, pinned application dependencies, pytest 9.2.0, Playwright 1.65.3 and Chromium build 1255. A fresh pip check reported no broken requirements.

From the application directory:

```powershell
$env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\lenovo\AppData\Local\ms-playwright'
$env:BRIEFREADY_E2E = '1'
..\.venv2\Scripts\python.exe -m pytest -q --tb=short --junitxml=test-results/junit.xml
```

## Latest upgrade evidence

- Existing 90 cases retained. Added 32 developer-curated intent scenarios and six browser cases for routes/native new tabs, theme/motion persistence, reduced motion/dialog/skip-link keyboard behaviour, reviewed graph activation/pruning, mobile navigation/filter/targets and base text contrast tokens.
- Existing graph tests now assert non-overlapping node boxes and existing approval tests assert that the current graph contains approved new features.
- The 32 cases pass their specified source/status/exclusion and Missing-decision checks. This is not an independent model-accuracy benchmark; broader language, entailment and general semantic matching remain limited.
- Final mobile checks passed after correcting transient overflow in the fold animation. No assertion was weakened to hide overflow.
- Fresh live Gemini probe succeeded with 3 validated provider rows, exact source evidence and retained payment exclusion. No secret was printed or committed.
- Repaired standalone judge smoke passed against the final preview. Seven final captures verify both themes, graph, intake, quote and mobile overview; capture workflow reported no page errors or mobile overflow and quote INR 46000.
- Theme/token contrast checks are limited to primary/secondary text on base backgrounds, not a complete WCAG certification. Touch hardware, screen readers, independent usability, production performance and public hosting remain unverified.

Read [TEST_CASE_RESULTS.md](TEST_CASE_RESULTS.md) for every expected/actual case, [UPGRADE_REPORT.md](UPGRADE_REPORT.md) for the rubric and [PREDEPLOYMENT_PLAN.md](PREDEPLOYMENT_PLAN.md) for the plan. Source JUnit/screenshots are in test-results; seven UI captures and intent-evaluation.json are in workspace outputs.

One non-failing Starlette/HTTPX TestClient deprecation warning remains. Docker engine was stopped; no container run is claimed. Public deployment remains on hold. Python 3.11/container compatibility is configured but the local run used 3.13.1.

## Earlier build and audit evidence (historical)

The sections below describe prior checks and known limits. The run above supersedes their 77/90 test counts. Earlier statements about missing conditional graph updates are superseded by the basic reviewed updates in version 0.4.

## Coverage and observed results

| Area | Actual checks and outcome |
| --- | --- |
| Extraction | Clear/vague/incomplete input, repeated evidence, newlines, coordinated negation and exclusions, contradictions and unknown keys passed. |
| Grounding | Fabricated/unrelated source quotes rejected; exact Unicode source offsets verified; exclusions preserved; concise contact quote retained with clause context. |
| Graph | Unique nodes/valid edges, missing decisions, conflict appearance, drag, zoom/reset, filtering and keyboard selection passed. |
| Interpretations | Catalogue/booking alternatives appear where relevant; selection stays hypothetical and never mutates approved requirements. |
| Brief/answers | Recorded answers require status review; original source survives edits; edits reset review; acceptance criteria and copied deliverables verified. |
| ScopeGuard | Existing-feature defect, redesign, explicit exclusion versus unmentioned feature, mixed repair/new work, add/remove operations and evidence/reasons passed. |
| Pricing | INR 30,000 + 5,000 + 4,000 + 7,000 = INR 46,000. Discount/paise rounding, non-billable classes, duplicate IDs/keys, invalid/non-finite inputs and calculated overflow checks passed. |
| Hourly | 2.5 hours at INR 1,500 plus INR 4,000 fixed, less 10% incremental discount: INR 36,975. Browser sample replacing auth fixed price with 2.5 hours: INR 44,750. |
| Revisions | Included allowance blocks extra fees; two features in one extra revision event produce one INR 1,000 fee and one used revision event. |
| Approval/rejection | Stale quote/unselected charge/tentative class/replay protections; original snapshot retention; removal approval; rejected request leaves versions and price unchanged; rejection survives reload. |
| Storage | Refresh persistence, separate browser contexts, same-origin stale-tab protection, corrupt/denied storage and export passed. |
| Security/errors | XSS text rendering, secret/static-file isolation, request caps/JSON validation, headers, synthetic prompt-like input, provider-error sanitisation, API failure and clipboard fallback passed. No general penetration-test claim. |
| Responsive | All six workspaces checked at 375px without horizontal overflow. Additional 390px live-workflow capture checked. Desktop screenshots inspected. |
| Deployment config | Render free-plan/root configuration, health route, secret environment declaration and PORT wiring passed static/configuration tests. |

## Live Gemini and separate integrated walkthrough

Live inference was explicitly tested using only synthetic requests and the existing server environment key. No key was printed or put into source files.

- The updated flat structured response schema succeeded with `gemini-3.1-flash-lite`. The standalone probe returned `status=success`, three accepted provider requirements, valid source evidence and preserved payment exclusion.
- A separate Chromium walkthrough used the actual running local server on port 8010 with **Use Gemini** enabled. Initial analysis returned `status=success` and five validated provider rows. ScopeGuard displayed a successful live response with four validated provider rows.
- That walkthrough reviewed the synthetic sample, saved a demonstration baseline, classified the change, calculated **INR 46,000**, recorded a demonstration approval and reloaded two saved versions. It reported **zero JavaScript page errors** and no mobile horizontal overflow.
- Sanitised metadata is in workspace `outputs/live-walkthrough.json`; six representative desktop/mobile captures are alongside it. Provider row counts are not an extraction-quality score and may include rows anchored by rules.

Provider failure behaviour is also covered with mocks for HTTP 400/401/403/404/429/503, invalid schema/JSON, timeout and local rate limiting. These tests do not require live quota exhaustion. Local-only consent mode was verified to avoid provider calls even with a configured key.

## Verification limits

- One dependency deprecation warning remains: Starlette's TestClient warns that the HTTPX integration is deprecated. It did not affect the passing suite; runtime does not depend on TestClient.
- Docker CLI was present, but Docker Desktop's Linux engine was stopped. Container build/run was not verified.
- No public Render deployment, anonymous hosted walkthrough, remote GitHub Actions run or public repository verification occurred.
- The Render/Docker settings target Python 3.11.14; dependency metadata supports 3.11, but local tests ran on 3.13.1. No separate 3.11/container execution is claimed.
- No labelled held-out extraction/classification benchmark, F1, question-reduction percentage, calibrated probabilities, independent user study, p95 latency target or exhaustive accessibility certification is claimed.
- The test suite cannot establish complete semantic accuracy, authenticated approvals, production multi-tenant security or immutable history; those are outside this guest prototype's design.

## Checklist audit refresh

The original 77 cases were rerun successfully before new checks were added. Newly added backend regressions reproduced three malformed-provider crashes and an unsupported quotation total before fixes. The final 90-case run passed with no skips. The new browser checks cover answer evidence after reload, contradictory baseline approval, acceptance retention and three damaged nested-storage shapes. Graph pan and Other/undecided also have direct assertions.

The standalone smoke script was repaired and independently passed against the restarted project-owned preview at http://127.0.0.1:8010. A fresh live Gemini probe returned success, three accepted provider rows, valid source evidence and preserved payment exclusion. Docker's engine is still stopped, so container verification remains blocked. Public deployment/repository/remote CI remain unverified.

Read [FEATURE_AUDIT.md](FEATURE_AUDIT.md) for all 24 areas and outstanding capability gaps. Read [TEST_CASE_RESULTS.md](TEST_CASE_RESULTS.md) for each collected case's expected output/state, actual result, runtime and source evidence. The earlier integrated screenshot walkthrough above is historical build evidence; the latest audit checks are identified separately here.
