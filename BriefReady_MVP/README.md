# BriefReady application

This is the deployable FastAPI application. See the [workspace README](../README.md) for setup and the complete judge walkthrough.

From this directory with Python 3.11+:

```powershell
python -m pip install -r requirements.txt
python -m uvicorn app:app --host 127.0.0.1 --port 8010
```

Open http://127.0.0.1:8010. No registration is required. Load the synthetic sample to explore BriefReady, ScopeGuard and ScopePrice. Optional Gemini requires a server environment key and explicit selection of Use Gemini; `.env` files are not automatically loaded.

The Round 3 branch has been merged into local **main** for **0.5.0** release preparation; CI not checked by this task. The final 15.0-minute watch observed hosted version **0.4.0** with health **PASS**; the 0.5.0 version check **FAIL** and rules-only synthetic analysis **PASS**. Source push **2f31ae0** succeeded; runtime 0.5.0 remains unverified. See the current release observations in README.md and TEST_REPORT.md. Read [the three-minute demo](../docs/DEMO_SCRIPT.md), [release checklist](../docs/RELEASE_CHECKLIST.md) and [release validation](RELEASE_VALIDATION.md) / TEST_REPORT.md. ARCHITECTURE.md describes ownership and DECISION_LOG.md records choices. ROUND3_DEMO.md retains longer workflow examples. CLARIFICATION_METHOD.md, INTEGRITY_FORMAT.md and SCOPE_DRIFT_METHOD.md define assumptions and limits. API/OpenAPI metadata is 0.5.0; the availability fix informed by the former held-out case is disclosed in evaluation/RESULTS.md. Earlier deployment/build history is retained in DEPLOYMENT.md, ROUND2_STATUS.md and CHANGELOG.md; AI assistance is disclosed in CONTRIBUTIONS.md.

Backend tests: `python -m pytest -q -m "not e2e"`. For browser tests install requirements-dev.txt and Chromium, set BRIEFREADY_E2E=1, then run `python -m pytest -q`. Live AI is verified separately using `python tests/probe_gemini.py`.
