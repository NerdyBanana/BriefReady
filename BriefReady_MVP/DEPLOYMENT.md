16 December 2026 - **Historical: superseded by 0.5.0, see README** (../README.md). Original dated claims below are retained as historical evidence, not current version, feature, test-count, CI or live-release status.

# GitHub and Render deployment

Deployed 10 December 2026. Live guest app: https://briefready-mvp.onrender.com. Public source: https://github.com/NerdyBanana/BriefReady. Free Python web service in Singapore, service ID `srv-dcctp6om7kps738dp2fg`, initial runtime source `3a82e359b13c067a99d6f28e41f115a0fa019eed`. No paid instance, disk or database was created.

Anonymous hosted checks passed: health; all 32 curated intent scenarios; expansion/defect comparison; INR 46,000 fixed quote and INR 44,400 discounted quote; duplicate-charge and empty-input rejection; frontend/font assets; full Chromium sample through approval/reload; mobile graph at 390px without page overflow; and separate guest-context isolation. The public repository was also read without authentication. These checks do not establish general language accuracy or exhaustive accessibility.

GitHub's Python 3.11 Linux runner passed all 130 tests. The Docker image built successfully; its first health probe hit a startup connection reset, so CI now retries transient connection errors and reports container logs on failure. The corrected Docker build/run/health job passed. Workflow: https://github.com/NerdyBanana/BriefReady/actions.

Hosted AI is now activated and verified. After the user's explicit authorization, the existing key was imported into Render's private environment and its temporary local import file was removed. Release `5e30c0b3506c0081142d934716f207a9b7d1db12` deployed successfully with `GEMINI_MODEL=gemini-3.1-flash-lite`. A synthetic public API request returned `Gemini + rules`, `status: success`, and three accepted requirements with valid source quotations and a preserved payment exclusion. The public browser consent flow independently returned successful Gemini analysis without page errors. `/health` reports `ai_configured: true`; its `inference_verified: false` deliberately means that the health endpoint itself does not run inference. The first-load note is live in the app and README. The full rules-based quote/approval/reload smoke test passed again after activation.

The deployment uses the existing Gemini project; no billing tier or Google key permissions were changed. Basic per-IP AI throttling is present; no global daily usage cap is claimed.

The public-repository source method avoids a GitHub OAuth installation. Render's creation screen stated that PR previews and automatic deploys require a Blueprint for this source method; use Manual Deploy for later releases. Free hosting sleeps after inactivity, so allow about a minute for a cold start: https://render.com/docs/free.

## Source layout

Publish the full workspace source, including `BriefReady_MVP/`, root `render.yaml`, root README/start script and `.github/workflows/ci.yml`. Root Render config sets `rootDir: BriefReady_MVP`. If publishing only the app directory as repository root, use its own `render.yaml` instead.

Exclude `.venv*`, `.qa-venv`, `.env`, real client data, keys, `tmp/`, generated test exports and browser caches. `.env.example` is a template, not automatically loaded. The repository is public and was verified anonymously. The included Actions workflow installs dependencies, runs backend/Chromium tests and probes a built Docker image; all jobs passed for the deployed release: https://github.com/NerdyBanana/BriefReady/actions/runs/48427454719.

## Render settings

1. Connect the repository. Use its root Blueprint or configure a Python web service manually.
2. Free instance; root directory `BriefReady_MVP` for the complete workspace repository.
3. Build: `pip install -r requirements.txt`.
4. Start: `uvicorn app:app --host 0.0.0.0 --port $PORT`.
5. Health check `/health`. Supplied Python setting: 3.11.14. Dependency metadata supports Python 3.11; local tests used 3.13.1.
6. Optional AI: add `GEMINI_API_KEY` as a SECRET environment variable and `GEMINI_MODEL=gemini-3.1-flash-lite`. The model must be available within the account's quota/budget. Rules mode needs no provider subscription.
7. Deploy and record the HTTPS URL after success. No server database or persistent disk is required.

## Verify the real deployment

In a private window open the product, public repository and later submission-document links. Run the full sample: analysis, graph, interpretations, answers, brief/checklist, baseline, comparison, INR 46,000 quote, approval, reload/history and export. Try a new request, reject path, separate guest context, provider failure, included defect, hourly quote, revision allowance and replay protection.

For AI, enable it and confirm an actual successful response; `ai_configured` alone is insufficient. Inspect current hosting-plan limits and measure startup. Do not claim listed features deployed until the live walkthrough succeeds.

## Optional Docker

From the application directory:

```powershell
docker build -t briefready-mvp .
docker run --rm -p 8010:8000 -e GEMINI_API_KEY -e GEMINI_MODEL briefready-mvp
```

The image runs as UID 10001 and uses `$PORT`, default 8000. Pass an existing environment variable or hosting secret; never put a secret value on a command line. Local Docker Desktop was stopped; the image build, container startup and health check have since passed on GitHub's Linux runner.
