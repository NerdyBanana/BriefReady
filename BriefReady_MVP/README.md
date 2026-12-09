# BriefReady application

This is the deployable FastAPI application. See the [workspace README](../README.md) for setup and the complete judge walkthrough.

From this directory with Python 3.11+:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8010
```

Open http://127.0.0.1:8010. No registration is required. Load the synthetic sample to explore BriefReady, ScopeGuard and ScopePrice. Optional Gemini requires a server environment key and explicit selection of Use Gemini; `.env` files are not automatically loaded.

Read PROJECT_CONTEXT.md, ARCHITECTURE.md, TEST_REPORT.md, CHANGELOG.md, DEPLOYMENT.md, ROUND2_STATUS.md, ROUND3_PLAN.md and CONTRIBUTIONS.md for actual implementation, limits, evidence and AI disclosure. Public deployment is not claimed.

Backend tests: `python -m pytest -q -m "not e2e"`. For browser tests install requirements-dev.txt and Chromium, set BRIEFREADY_E2E=1, then run `python -m pytest -q`. Live AI is verified separately using `python tests/probe_gemini.py`.
