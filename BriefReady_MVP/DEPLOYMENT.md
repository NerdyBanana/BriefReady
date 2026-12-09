# GitHub and Render deployment

Deployment started 10 December 2026. Public source repository: https://github.com/NerdyBanana/BriefReady. Render service creation and live verification are in progress. The latest local suite passed 130 tests, including 29 Chromium tests.

## Source layout

Publish the full workspace source, including `BriefReady_MVP/`, root `render.yaml`, root README/start script and `.github/workflows/ci.yml`. Root Render config sets `rootDir: BriefReady_MVP`. If publishing only the app directory as repository root, use its own `render.yaml` instead.

Exclude `.venv*`, `.qa-venv`, `.env`, real client data, keys, `tmp/`, generated test exports and browser caches. `.env.example` is a template, not automatically loaded. Create a PUBLIC GitHub repository and upload/commit source. Verify anonymous browsing. The included Actions workflow installs dependencies, runs backend/Chromium tests and probes a built Docker image; those remote CI jobs have not run in this session.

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

The image runs as UID 10001 and uses `$PORT`, default 8000. Pass an existing environment variable or hosting secret; never put a secret value on a command line. Container execution was not tested because Docker Desktop's Linux engine was stopped.
