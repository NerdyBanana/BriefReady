# BriefReady application

This is the deployable FastAPI application. See the [workspace README](../README.md) for setup and the complete judge walkthrough.

From this directory with Python 3.11+:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8010
```

Open http://127.0.0.1:8010. No registration is required. Load the synthetic sample to explore BriefReady, ScopeGuard and ScopePrice. Optional Gemini requires a server environment key and explicit selection of Use Gemini; `.env` files are not automatically loaded.

The local Round 3 build is on `codex/round3-commitments`; public hosting was not changed. Read [the three-minute demo](../docs/DEMO_SCRIPT.md) for the current click sequence, [visible-gap validation](VISIBLE_GAPS_VALIDATION.md) / TEST_REPORT.md for checks, ARCHITECTURE.md for ownership and DECISION_LOG.md for choices. ROUND3_DEMO.md retains the longer workflow examples. CLARIFICATION_METHOD.md, INTEGRITY_FORMAT.md and SCOPE_DRIFT_METHOD.md define assumptions and limits. API version metadata remains 0.4.1 until a release is published. Earlier deployment/build history is retained in DEPLOYMENT.md, ROUND2_STATUS.md and CHANGELOG.md; AI assistance is disclosed in CONTRIBUTIONS.md.

Backend tests: `python -m pytest -q -m "not e2e"`. For browser tests install requirements-dev.txt and Chromium, set BRIEFREADY_E2E=1, then run `python -m pytest -q`. Live AI is verified separately using `python tests/probe_gemini.py`.
