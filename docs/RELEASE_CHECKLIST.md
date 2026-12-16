# BriefReady 0.5.0 — local release checklist

## Final release observations

Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation.

Last complete local preflight: **258/258 passed**, zero failures/errors/skips (pytest **410.10s**, one existing dependency warning). That is retained evidence from the preceding release task; the full suite was not rerun for this documentation-only update. Application and test files remain unchanged.

Historical release watch: the earlier 15-minute watch observed a healthy 0.4.0 service and no rollback was used. The fresh 0.5.0 observation above supersedes that earlier pending/unverified hosted-version status; it does not rewrite the earlier observation. No rollback is needed or used in this documentation-only task.



The original preparation was documented on 16 December 2026. The earlier authorised release task pushed source and observed an older healthy service. This latest documentation-only task now verifies hosted version 0.5.0 and records its three passing HTTP checks; it does not change application code, merge or alter Render settings. Procedures below remain reference instructions, not a second release-push attempt. Local `main` includes a clean fast-forward of `codex/round3-commitments`; no conflicts. Both `1e122b8` (evaluation baseline) and `1fdb6bf` (previous published commit per retained repository/handoff) are ancestors. The Render dashboard/deployed commit SHA was not inspected; the live API version was checked and is recorded above. Confirm the actual previous deployed SHA before any future rollback.

## Local acceptance

- API/OpenAPI version: **0.5.0**. Changelog: [CHANGELOG.md](../BriefReady_MVP/CHANGELOG.md).
- Availability regressions: [three new projects](../evaluation/cases_regression) outside both frozen splits and [UI tests](../BriefReady_MVP/tests/test_availability_regression.py). Recorded answers/planning review never approve work or change price.
- Original case files, manifest, execution record and raw result remain unchanged. [RESULTS.md](../evaluation/RESULTS.md) retains original held-out new-arm **46 / 23 / 8** beside after-fix **48 / 22 / 9** (questions / missed / labelled errors). The set informed this fix and is **no longer a clean test**. Extra questions and labelled errors are disclosed, not relabelled away.
- Full-suite and scan results: [RELEASE_VALIDATION.md](../BriefReady_MVP/RELEASE_VALIDATION.md). Fresh `BRIEFREADY_E2E=1` run: **258/258 passed**, no failures/errors/skips, including all **242 baseline cases plus 16 new checks** (pytest 336.59s). Worktree/reachable-history pattern scan is clean; .env is ignored and untracked. One existing Starlette/HTTPX warning remains. Docker build/run and remote CI are unverified locally.

## Build contract

Both Render YAML files still use the existing free native Python service, Python **3.11.14**, `pip install -r requirements.txt`, `uvicorn app:app --host 0.0.0.0 --port $PORT` and `/health`. Repository-root YAML selects `rootDir: BriefReady_MVP`; the nested YAML is equivalent inside that directory. There is no new runtime dependency or infrastructure.

Dockerfile context is `BriefReady_MVP`: Python **3.11.14-slim**, pinned requirements, app.py and the whole static directory (including new Round 3 assets), unprivileged user and `${PORT:-8000}`. The existing CI workflow checks out the whole repo, installs pinned development requirements, installs Chromium, enables E2E and uses that Docker context. [Release tests](../BriefReady_MVP/tests/test_release.py) check these file paths, installed direct dependency pins and the 0.5.0 metadata. Docker's engine is unavailable locally; no local image build/run or new remote CI execution is claimed. Existing workflow/config files were inspected and left unchanged.

## Owner's push, from the repository root in PowerShell

First ensure `git branch --show-current` is **main** and `git status --short` is empty. Inspect `git log --oneline origin/main..main` and confirm that the local release is the intended publication. Fetch only when you are ready:

```powershell
git fetch origin
git merge-base --is-ancestor origin/main main
```

If the last command exits nonzero, stop: remote main has moved, and these instructions must be reconciled with the new history before pushing. Do not force push. With the checks satisfied, the exact publication command is:

```powershell
git push origin main
```

This pushes **local main to origin/main**. No tag, credentials or deployment API call is needed. Confirm the remote URL privately; never paste tokens into commands or this repository.

## What Render will do after the owner's push

If the service is linked to this repository's **main**, Render's **On Commit** mode builds/deploys a new commit automatically; **After CI Checks Pass** waits for the configured checks; **Off** requires an owner-triggered manual deploy. Verify the dashboard's linked branch, root directory and Auto-Deploy mode before pushing—YAML inspection does not establish those live settings. On a native rebuild, the configured command installs pinned requirements, starts Uvicorn on `$PORT` and checks `/health`. Existing private Gemini environment settings stay in Render; this release does not transfer or change credentials. See [Render deploy documentation](https://render.com/docs/deploys).

Export the guest workspace and retain its checkpoint outside browser storage before release/rollback. An older client does not understand all new evidence metadata and may invalidate it if it saves. Hosting rollback does not restore or migrate browser-local data.

## Owner's one-command smoke check, after deployment only

```powershell
.\.venv2\Scripts\python.exe tools/final_phase_status.py https://briefready-mvp.onrender.com
```

Given an HTTP(S) origin, the script prints one **PASS/FAIL** each for `/health`, `/openapi.json` version **0.5.0**, and a synthetic `/api/analyze` call with **use_ai=false**. It exits nonzero on any failure and does not print response bodies or credentials. Default timeout is 75 seconds per request; use `--timeout` if needed. This checks rules-only functionality, not Gemini inference, load or UI. Local service/simulated responses were exercised during preparation; the later tasks additionally ran real rules-only live checks, with the latest 0.5.0 results recorded above. The previous final-phase artifact was `outputs/final_phase_status_2026-12-14.json`; no reusable checker source was tracked, so this tracked CLI replaces its ad-hoc collection step without running AI.

## Owner's rollback to previous published code

Before rollback, export browser data, confirm a clean **main** checkout at the repository root, and confirm **1fdb6bf** is still the desired previous published version. These commands create a new rollback commit with that commit's tracked file tree, preserving history; they do not reset or force-push main:

```powershell
git restore --source=1fdb6bf --staged --worktree -- .
git commit -m "Restore previous published BriefReady release"
git push origin main
```

The push follows the same Render mode rules above. The restored code's OpenAPI version is **0.4.0**, so the 0.5.0 checker should then fail its version check intentionally; verify `/health` and the expected rolled-back version instead. The restore removes the newer checker from the rollback worktree. As an alternative, the owner can select a previous successful deployment in Render; dashboard rollback disables auto-deploy, while API rollback does not, and available artifacts depend on retention. See [Render rollback documentation](https://render.com/docs/rollbacks). None of these rollback commands were executed.
