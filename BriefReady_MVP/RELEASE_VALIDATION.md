# 0.5.0 local release validation — 16 December 2026

## Baseline and policy boundary

Baseline was the unchanged 011c4ad Task 5 build: **242 passed**, with `BRIEFREADY_E2E=1`, JUnit `test-results/visible-final.xml`. Reused before modifying Task 6; no intervening product changes. The minimal production fix is confined to Clarifier.sync enquiry/availability retention. Only app.py version metadata changes during release preparation. Priors, ranking formula, app.js, chain, drift and Decimal pricing remain unchanged.

Three new AI-labelled regression projects live in evaluation/cases_regression, outside both immutable original splits. UI checks cover unreviewed answers remaining queued; explicitly reviewed irrelevant and resolved answers leaving the queue while retaining evidence/reload/chain validity; and confirmation without an answer failing to prune. Each checks approval snapshots, quote, base, rates, revision use and pending changes remain unchanged. The existing eight-project assertion now exposes the newly retained availability question under the unchanged salon-enquiry labels; no fixture was relabelled.

Original held-out new-arm **46 questions / 23 missed / 8 errors → 48 / 22 / 9**. Development **57 / 12 / 0 → 58 / 12 / 1**. The named-slot miss is corrected, at the cost of two extra held-out questions and one extra labelled error. The held-out set informed this fix and is no longer clean. No further tuning followed this inspection. evaluation/results.json retains its original byte hash, all original case hashes/manifest are unchanged, and a separate explicit policy_revision.json pins authorised source changes. Current diagnostic artifacts are in evaluation/after_fix/.

## Local release checks

Local main fast-forwarded cleanly to codex/round3-commitments with no conflicts. Both 1e122b8 and 1fdb6bf are ancestors. Version 0.5.0 is checked from actual OpenAPI metadata. Release tests check all installed direct pins, both Render YAML configurations, Docker COPY/context/start paths, CI E2E setup and actual static assets. Configuration was left unchanged. Docker engine is unavailable, so no new local container build/run is claimed. No remote CI or production service was contacted.

tools/final_phase_status.py is tested using simulated success/failure responses and the actual local FastAPI test service. Every synthetic POST sets use_ai=false, checks grounded website output and provider-not-called status, reports three PASS/FAIL lines, and returns failure for incorrect version, health, malformed analysis, provider usage or unreachable service. It does not echo credentials/bodies. The old final-phase JSON artifact had no tracked reusable collection script; this CLI makes that status step reproducible without AI.

tools/scan_secrets.py scans non-ignored worktree files and all reachable Git blobs/commit/tag objects, including deleted historical content, for known provider-token/private-key formats and suspicious quoted credential assignments. It reports finding names/paths only. Tests include detecting a removed synthetic token in a temporary Git history, ignored private .env, and output redaction. The repository is not shallow. The pre-commit repository/history scan is **clean** (132 worktree files and 263 reachable blob/commit/tag objects), and .env is ignored and untracked; the command is also repeated after committing. This is a pattern-based scan, not proof of absence; ignored private environment contents are deliberately not printed or tracked.

A release inspection reproduced a Linux CI issue before completion: the first Windows raw result checksum differed from Git's LF-normalised blob solely by CRLF formatting. The verification guard now accepts those checkout newline forms only and still rejects changed JSON content. Original source data, checksum record and scores are untouched. A dedicated regression tests LF/CRLF success and content-tamper refusal. The incomplete first release run was stopped, not counted as acceptance; the full suite was restarted after this plumbing-only correction.

## Full suite

Run from BriefReady_MVP in PowerShell:

```powershell
$env:BRIEFREADY_E2E = '1'
$env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\lenovo\AppData\Local\ms-playwright'
..\.venv2\Scripts\python.exe -m pytest -q --tb=short --junitxml=test-results/release-final.xml
```

Final complete run: **258 passed, 0 failures, 0 errors, 0 skipped**; pytest **336.59s**, JUnit **336.393s**, `test-results/release-final.xml`. All **242 baseline cases** remain present and passing, plus **16 new cases**: four availability policy checks, eleven release/status/secret checks, and one result-checksum portability regression. JUnit classname/name comparison found zero missing baseline cases. The three requested regression cases all pass; no answer/review changed commercial state. One existing Starlette/HTTPX deprecation warning remains.

The 16/16 evaluation rerun completes offline with provider off; original labels/manifest/raw data remain unchanged, with the disclosed informed-held-out tradeoff. The owner smoke checker is tested against a local live FastAPI process and simulated failures only. [Release and rollback checklist](../docs/RELEASE_CHECKLIST.md) contains the owner's exact commands; none were executed during preparation. No push, deployment, remote CI, production smoke call or container build/run occurred. Local tests do not establish production Gemini inference, full accessibility conformance or a judge score.
