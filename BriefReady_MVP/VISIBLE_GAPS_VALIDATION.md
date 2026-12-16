16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Task 5 — visible drift and accessibility validation

## Scope and boundaries

Part A diagnoses `hold-clinic-slot-enquiries` as a bug relative to the synthetic reference labels: the enquiry branch prunes availability before any reviewed answer resolves it. The proposed policy fix is **not applied**. See [Known limitation](../evaluation/KNOWN_LIMITATION.md). The held-out set must not be used to tune ranking, priors or rules.

Part B adds a presentation layer over the existing drift engine. It does not change ranking, priors, canonical hashing, import validation, pricing, persistence or approval handlers. `app.py`, `static/app.js`, `static/clarification.js`, `static/drift.js`, `static/integrity.js` and `static/workspace-import.js` remain unchanged. `evaluation/run_eval.py` only includes the checked-in limitation in generated narrative reports so a later run cannot erase it; scoring, cases, manifest and first held-out raw results stay frozen.

## Verification method

Baseline with `BRIEFREADY_E2E=1`: **231 passed**, JUnit `test-results/visible-baseline.xml`, 313.29 seconds reported by pytest. One existing Starlette/HTTPX deprecation warning remains.

New `tests/test_visible_round3.py` covers:

- An explicitly reviewed add/remove reversal, three accessible tabs with wrapping arrows and Home/End, **0 net / 2 events**, unchanged agreed prices, no writes from tab interactions, and reconciliation after reload.
- Pending unresolved matches, dashed pending versus double-border hypothetical states, expandable source/rule basis, rejection isolation from approved totals and prices.
- First health success, first workspace success and first workspace failure: freeze the browser clock, hold the response, assert no notice before five seconds, a live notice after it, no focus change, clearing after completion, and no stale timer.
- Six palette/theme combinations at 375×812 with OS reduced motion: visible focus, graph Space/Escape, all comparison tabs, expanded pending paths and verified import preview/cancel; 44px visible controls, no horizontal document overflow, text contrast of at least 4.5:1 and graph edge contrast of at least 3:1 on the exercised elements. CSS sRGB colour-mix values are decoded correctly, including hovered backup controls.

An initial clock test used a running mock clock and crossed the threshold while the harness executed; freezing it removed this timing artefact without changing the product's 5000ms threshold. A later contrast test parser treated CSS `color(srgb ...)` components as 0–255 instead of 0–1; the parser was corrected and the hovered import-backup control explicitly exercised. Failed intermediate runs are not counted as final acceptance.

## Full suite

Run from BriefReady_MVP in PowerShell:

```powershell
$env:BRIEFREADY_E2E = '1'
$env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\lenovo\AppData\Local\ms-playwright'
..\.venv2\Scripts\python.exe -m pytest -q --tb=short --junitxml=test-results/visible-final.xml
```

16 December 2026 final full suite: **242 passed, 0 failures, 0 errors, 0 skipped**, 472.63 seconds reported by pytest (JUnit 472.360s). All **231 baseline cases** remain present and passing, plus **11 new cases**; comparison uses each JUnit classname/name pair. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/visible-final.xml`. The preceding focused run passed all 11 cases in 57.11s; the final run also includes the strengthened unchanged-price assertion for the two agreed included revisions. No existing assertions were removed.

All four evaluation-frozen source/reference fingerprints and all 32 case fingerprints still match the manifest. The first held-out raw `results.json` still matches its original byte SHA-256 in `execution_record.json`; no case relabelling or tuning occurred. The report generator preserves the Known limitation, and every local link in the changed README/architecture/validation/demo documents resolves. Baseline commit `1e122b8` remains an ancestor. Core app, drift, integrity and pricing sources have no diff. [Three-minute demo](../docs/DEMO_SCRIPT.md) provides exact click steps and a limitation per commitment. No push, merge or deployment.

## Limits

Scripted local Chromium checks are not independent accessibility certification, a screen-reader study, a cross-browser audit or a judge-score guarantee. Contrast measurements cover exercised text/control/graph states; there is no claim of exhaustive WCAG conformance. The service notice needs the page's scripts to load and cannot speed up hosting. Guest durability and the documented availability-pruning bug remain unresolved; no deployment or hosted AI verification is claimed.
