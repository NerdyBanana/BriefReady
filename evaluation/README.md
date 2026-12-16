# Labelled evaluation case format

## Task 6 authorised policy revision

The enquiry availability fix was informed by the named held-out regression, so the reused held-out set is **no longer a clean test**. `cases/`, `manifest.json`, `results.json` and `execution_record.json` remain immutable. `policy_revision.json` explicitly permits fingerprint changes only in clarification.js (this policy) and app.py (release metadata). Other product/reference hashes and all case hashes are still checked. No prior weights or ranking formulas changed.

The same one-command runner now defaults to `after_fix/` and refreshes the comparison in this RESULTS.md; original raw results are never overwritten, even with an explicit root output directory. `--output-dir PATH` isolates reruns, including in tests. Both before/after split tables and per-project regressions are shown; more questions/errors are not presented as a win. `cases_regression/` contains three new AI-labelled projects, excluded from both original splits and aggregate metrics. Their UI tests cover unresolved, separately reviewed irrelevant, and separately reviewed resolved availability with retained history, plus a negative confirmation-without-answer check. These are policy regressions, not independent validation or relabelled held-out projects.

The original Windows raw checksum is retained in execution_record.json. Verification accepts LF/CRLF formatting conversion by Git, without accepting any other byte/content change; a regression test checks both checkout forms and rejects altered JSON. Frozen source/case hashes already use the manifest's LF normalisation. The local original raw bytes still match the recorded checksum exactly.

## Task 4 package

Run one command from the repository root: `.\.venv2\Scripts\python.exe evaluation\run_eval.py` on this Windows checkout, or `python evaluation/run_eval.py` in an activated environment. It uses existing pinned development dependencies and installed Playwright Chromium, performs no installation or network requests, disables the provider and starts no server. `--split development --output-dir PATH` runs development only; default runs both splits and writes results.json / RESULTS.md here. The subprocess test uses a temporary output directory.

`cases/` contains **32 separately identified synthetic projects**, one JSON each. `manifest.json` fixes 16 development and 16 held-out paths, case hashes and product-source hashes before the first held-out execution. Hashes normalise CRLF to LF for portable checkouts. The runner refuses changed product/case files, split overlap or duplicate project IDs. Held-out files were not used to tune rules, priors or ranking. Their author knew the product, so this is not independent blind validation.

All Task 4 reference annotations are **Codex / AI-authored**, without independent human review. The original eight fixtures are explicitly development; their critical annotations were extended for the full-question evaluation. Each JSON includes `id`, `project_id`, `root`, `message`, `answers`, `critical`, `acceptable`, `already_stated`, `difficulty`, `concept`, `split`, and `labels` (by/kind/origin/review status and per-critical-decision rationale). Roots cover catalogue, booking, business website, e-commerce and other. Other concepts include offline audio, reports, inventory and translation. Hard cases cover vague, contradictory, nothing-stated, already-detailed and named-slot enquiry messages.

Labels identify decisions still requiring clarification, not every feature name in a message. `acceptable` are useful noncritical questions; `already_stated` are redundant if asked again. Custom keys map only to the generic custom_scope label, never automatically to every required custom decision. Structured fixture answers and explicit review simulate the workflow; no free-text answer interpretation, agreement or price is evaluated. See RESULTS.md for queue completion, matched complete-coverage prefixes, raw miss/error counts, probability scoring only where used, regressions and limits. The held-out named-slot enquiry case misses availability in the new branch policy; it is reported without changing that policy.

Keep new annotations separate from this frozen manifest if later product changes are made. An independent human-labelled test set and broader coverage are still needed; these synthetic measurements are not a general accuracy claim.

## Earlier fixture history (superseded by the package above)

The earlier clarification fixtures are in `../BriefReady_MVP/tests/fixtures/round3_clarification_projects.json`. Each case has a unique project `id`, domain `root`, explicit structured `answers` keyed by decision, and the `critical` decision keys expected for that journey. Keep cases for different projects separate. Record who labelled a case, the reason each decision is applicable, and any ambiguity when expanding the dataset; do not invent verified human labels for the existing developer-authored cases.

Existing examples are synthetic development cases, not held-out client evidence or a calibration dataset. Do not count test parameter variants as independently labelled projects. Those eight were the scope before Task 4. The frozen 32-project package above now supersedes that limited evaluation; no clarification product logic was changed.

Run the existing comparison from BriefReady_MVP with `BRIEFREADY_E2E=1` and `python -m pytest -q tests/test_round3_browser.py -k project_separated`. On Windows set the environment variable in PowerShell first. Results go to `test-results/clarification-evaluation.json`. `CLARIFICATION_METHOD.md` defines the frozen Round 2 reference, controlled answer/status mapping, stopping rule and limits.

Integrity import cases instead describe exported schema/version, remembered checkpoint, deliberate mutation, expected first broken event or payload refusal, expected read-only preview, and whether replacement is allowed. They must assert that current workspace/approved records and totals remain unchanged before explicit replacement, and that restored totals equal the selected export afterward. These adversarial fixtures are not NLP accuracy cases.
