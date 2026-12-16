# BriefReady 0.5.2 - release checklist

## Source and hosted release truth

Source version: **0.5.2**. Live URL: https://briefready-mvp.onrender.com. Deployment for this project's free-tier Render service is **manual**. A push publishes source; it does not establish the hosted version. At review time open [/openapi.json](https://briefready-mvp.onrender.com/openapi.json) and read **info.version**. Record only what it shows then. This task does not contact or poll the live site and claims no current hosted version, deployed Git SHA or live Gemini inference. **CI not checked by this task; result TO BE CONFIRMED.**

Latest local full suite: **273/273 passed, zero failures/errors/skips (JUnit 597.38s)** with BRIEFREADY_E2E=1. The preceding 0.5.1 baseline passed 272/272; prior results are historical local evidence, not CI. See [TEST_REPORT.md](../BriefReady_MVP/TEST_REPORT.md). This release adds only walkthrough/comparison text and documentation plus release metadata: no analysis, ranking, prior, chain, drift or pricing logic changes.

Team contributions, roadmap items/owners/dates, label-review facts, outside-tester facts and CI result remain **TO BE CONFIRMED**. No independent human validation exists yet. All eight limits in README and the handoff remain applicable.

## Local acceptance and build contract

- Run the full suite with BRIEFREADY_E2E=1. The new ScopeGuard hint test must show both exact strings while the real API's classifications, selection flags, quotation and versions stay unchanged through guide navigation/reload.
- Analysis/clarification/integrity/drift/workspace-import engines and original sample text/rates remain unchanged. app.py and the smoke checker advance version metadata only; the evaluation metadata fingerprint follows that change, with frozen cases/labels/results untouched.
- Scan tracked files and reachable history for secrets using the existing redacted checker; keep .env ignored and untracked. Pattern scanning is not exhaustive, and no secret value belongs in output.
- Both existing Render YAML files use the native Python service, Python 3.11.14, pinned requirements, `uvicorn app:app --host 0.0.0.0 --port $PORT` and /health; root YAML selects BriefReady_MVP. No runtime dependency or infrastructure is added.
- Docker uses BriefReady_MVP as context, Python 3.11.14-slim, pinned requirements, app.py and all static assets, an unprivileged user and `${PORT:-8000}`. The existing CI definition installs development requirements/Chromium and enables E2E. File/pin tests do not prove container execution or green CI; Docker build/run remains unverified locally.

## Publication and owner-operated Render deployment

1. Export guest data and retain the head outside this browser. A release/rollback does not restore browser-local data; an older client can invalidate unfamiliar evidence if it saves.
2. Verify local branch **main**, a clean working tree and the intended commits. The authorised publication is one ordinary, non-force push:

```powershell
git push origin main
```

3. The owner deploys the intended latest **main** commit manually in the existing Render service. Check linked branch/root directory and the selected source commit. The existing build installs pinned requirements, starts Uvicorn and uses /health. Keep existing private Gemini environment settings private; this change neither transfers nor alters credentials. No deployment action is performed by this task.
4. After the manual deployment completes, open /openapi.json and read **info.version**. Compare it with source **0.5.2**. If different, report the observed hosted string; do not call the source version deployed merely because Git push succeeded.
5. If desired, the owner can run the existing checker after deployment:

```powershell
.\.venv2\Scripts\python.exe tools/final_phase_status.py https://briefready-mvp.onrender.com
```

It prints PASS/FAIL for /health, /openapi.json matching **0.5.2**, and one synthetic /api/analyze call with **use_ai=false**, exiting nonzero if any fail. It does not print response bodies or credentials. The default per-request timeout is 75 seconds. These checks exercise rules-only HTTP functionality, not Gemini inference, load, UI behavior, human validation or CI. The release tests exercise this script only against simulated responses and a local server in this task; no live command is run here.

## Cautious rollback reference - owner verification required

The repository retains **1fdb6bf** as an earlier historical published-code reference. It is **not asserted to be the current previous deployment**. First confirm the desired rollback commit/deployment privately in Render, inspect its source/version, export browser data and ensure a clean main checkout. If and only if 1fdb6bf is the intended target, the historical tree-restore commands are:

```powershell
git restore --source=1fdb6bf --staged --worktree -- .
git commit -m "Restore previous published BriefReady release"
git push origin main
```

These preserve Git history; never force-push. They are reference instructions only and are not executed here. Publish the chosen restore and deploy it manually in Render, or use the owner's selected previous successful Render deployment. Check actual hosted info.version after rollback. A checker pinned to 0.5.2 will intentionally fail its version check for a different restored source version; verify that version and health explicitly. Hosting rollback does not repair, restore or migrate guest data.

## Limits kept visible

Priors are uncalibrated expert assumptions; the heuristic is not a probability. Evaluation is AI-labelled and the formerly held-out set informed a later fix, so it is no longer clean. Hashes neither authenticate clients nor establish trusted time/legal admissibility; consistent rewrite/truncation requires an external checkpoint and ancestor checkpoints anchor only their prefix. Legacy history stays unverified. Dependency/matching coverage is curated and incomplete; uncertain matches stay Unclear and paths/counts do not price effort. Docker execution and green CI are unverified here; accessibility checks are scripted Chromium only. No account, cross-device sync, independently authenticated sign-off or payment collection is added. Answers, pending/rejected drift and hypothetical impact never approve work or change agreed price.
