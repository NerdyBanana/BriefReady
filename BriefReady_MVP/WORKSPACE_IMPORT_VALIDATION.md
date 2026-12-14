# Verified workspace import acceptance

Scope: Task 3, integrity commitment only, on codex/round3-commitments. No push, merge, deployment, pricing change or other feature. Baseline 1e122b8 remains an ancestor; API metadata remains 0.4.1. DECISION_LOG.md and the new root evaluation/README.md retain the baseline/evaluation contracts.

Baseline before activation: **211 passed**, 261.61s, BRIEFREADY_E2E=1; `test-results/import-baseline.xml`.

Final full suite: **230 passed, 0 failures, 0 errors, 0 skipped** (JUnit 318.174s), including all **211 baseline cases and 19 new import/vector cases**. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/import-final.xml`. All prior cases are present and passing; no existing assertions were removed.

From BriefReady_MVP in PowerShell set `$env:BRIEFREADY_E2E='1'` and run `..\.venv2\Scripts\python.exe -m pytest -q --junitxml=test-results/import-final.xml`. Set PLAYWRIGHT_BROWSERS_PATH to the installed Chromium cache if necessary. The focused command is the same pytest command with `tests/test_workspace_import.py`. Provider use stays disabled in these synthetic tests.

## Covered behaviours

- Export a baseline with a pending quoted proposal, clear storage, preview with a matching remembered head, explicitly import, reload: identical workspace/head, approved-version count and saved totals; no pricing/inference call.
- Offer current-workspace backup; selecting, cancelling or dismissing confirmation leaves current state unchanged.
- Refuse altered events, unknown chain schema, extra current/nested/historic fields; retain text-only inspection and identify the broken event.
- Detect a consistent suffix truncation against an external remembered head. Clearing that head permits local-only consistency and explicitly states its detection limits.
- Stage a supported pre-chain legacy migration with explicit opt-in; retain historical versions/prices and create only one unverified legacy import event.
- Reject oversized files, malformed JSON, NaN/overflow numbers, duplicate and unsafe fields before replacement.
- Block overwriting a newer same-tab/other-tab workspace; failed quota write cannot partially apply an import.
- Fixed optional-field absent/present/null canonical vectors and SHA-256 digests are distinct and match independently computed hashlib values. Existing Unicode/emoji/decimal-string vectors remain covered.

The first focused run exposed Windows-invalid screenshot names from raw JSON test parameters; fixed labels retain the same assertions. No product assertion was weakened.

## Limits

Only known schema-1 and supported pre-chain exports load; unknown/broken formats remain read-only. Legacy past is unverified, and proposals lacking a usable historical fingerprint are not silently revived. Read-only inspection shows the first 4,000 characters, not an editable/imported project. Hashing does not authenticate a client or establish legal admissibility. Without an external checkpoint consistent rewriting/truncation can remain undetected. The evaluation README defines format only; the unrelated 20+ clarification-case/runner/results gap remains open.
