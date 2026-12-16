# Round 3 commitments - implemented in 0.5.0

16 December 2026 documentation update. Local main contains all three commitments; application metadata is 0.5.0. The latest complete local suite has 258 passing cases; the documentation-only rerun is recorded in TEST_REPORT.md. CI not checked by this task. The final 15.0-minute watch observed hosted version **0.4.0** with health **PASS**; the 0.5.0 version check **FAIL** and rules-only synthetic analysis **PASS**. Source push **2f31ae0** succeeded; runtime 0.5.0 remains unverified. See the current release observations in README.md and TEST_REPORT.md.

| Commitment | Implemented workflow | Evidence and limits |
| --- | --- | --- |
| Probabilistic clarification | Labelled expert assumptions, conditional information gain, separate answer/planning review, override/defer, deterministic fallback; enquiry availability requires its own answer review | CLARIFICATION_METHOD.md; tests/test_round3_browser.py and tests/test_availability_regression.py; assumptions are uncalibrated |
| Temporal evidence integrity | Stable IDs, source/answer/review/approval lineage, canonical SHA-256 event/state verification, external checkpoints, verified import with confirmation and legacy opt-in | INTEGRITY_FORMAT.md; tests/test_round3_browser.py and tests/test_workspace_import.py; no authentication/legal proof; legacy past unverified |
| Cumulative drift and downstream paths | Original/latest/pending comparisons, separate net/events, three accessible tabs, version reconciliation, unresolved states and source/rule basis | SCOPE_DRIFT_METHOD.md; tests/test_visible_round3.py; curated structural prompts, no effort/price inference |

An answer, drift view or impact path never approves work, creates a charge or changes price. Source evidence, recorded answers and reviewed decisions remain separate. Pricing remains in the existing Decimal engine. Unicode code-point offsets are preserved and JS highlighting handles UTF-16.

## Evaluation and evidence

There are 32 AI-labelled projects with unchanged 16/16 original split membership, plus three regression projects outside both splits. The former held-out set informed one later availability fix and is no longer clean. Held-out new-arm questions / missed / errors: **46 / 23 / 8 before -> 48 / 22 / 9 after**; development **57 / 12 / 0 -> 58 / 12 / 1**. Original labels/results remain intact. Priors and ranking formulas were not tuned. These are diagnostic counts, not a general accuracy claim.

The older eight-project fixture comparison is historical development evidence, not the full evaluation package. The earlier claim that all product rules remained frozen applies only to Task 4; Task 6 explicitly changed the enquiry availability gate. See [the detailed evaluation](../evaluation/RESULTS.md).

## Roadmap after Round 3

Items, owners and target dates: **TO BE CONFIRMED**. No roadmap commitment was supplied. See [the confirmation template](../docs/ROADMAP.md). Independent review/testing, CI and live confirmation remain open fields, not completed results.

Use [the final handoff](../docs/FINAL_HANDOFF.md), [three-minute demo](../docs/DEMO_SCRIPT.md), [release checklist](../docs/RELEASE_CHECKLIST.md) and TEST_REPORT.md. Docker image build/run is unverified locally; accessibility checks are scripted Chromium only. All eight consolidated limits are in README.md.

16 December 2026 - **Historical: superseded by 0.5.0, see README** (../README.md). The complete earlier 0.4.1 branch snapshot, proposals and frozen-rules statement are retained in [the plan archive](../docs/history/ROUND3_PLAN_BEFORE_0_5_DOCS.md), not as current commitments.
