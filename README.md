# BriefReady — guest MVP and Round 3 commitments

Local **main** now includes `codex/round3-commitments` and the **0.5.0** release preparation. Start `./start.ps1 -Port 8011` and open http://127.0.0.1:8011. Follow [the three-minute demo](docs/DEMO_SCRIPT.md), [release checklist](docs/RELEASE_CHECKLIST.md) and [release validation](BriefReady_MVP/RELEASE_VALIDATION.md). The longer [Round 3 demo](BriefReady_MVP/ROUND3_DEMO.md) retains additional examples. This release is prepared locally; nothing has been pushed or deployed. API/OpenAPI metadata is 0.5.0. The availability fix used the former held-out result, so [before/after evaluation](evaluation/RESULTS.md) is diagnostic, not a clean held-out test.

BriefReady helps freelance web developers turn client messages into reviewed briefs, compare later requests with agreed scope, and propose itemised prices for additional work.

The app uses HTML/CSS/JavaScript, FastAPI, Pydantic, NetworkX and optional server-side Gemini. No registration or database is needed for the guest demo.

Live guest demo: [briefready-mvp.onrender.com](https://briefready-mvp.onrender.com). Public source: [NerdyBanana/BriefReady](https://github.com/NerdyBanana/BriefReady). Hosted guest, API, mobile, pricing and actual Gemini inference checks passed on 10 December 2026. Gemini is configured server-side; the consent switch enables it, and rules mode remains available. The free instance can take about a minute to wake after inactivity.

## Start on this computer

```powershell
.\start.ps1
```

Open http://127.0.0.1:8010, choose **Start a project brief**, then **Load sample project**. The existing `.venv2` contains the app and QA dependencies. Keep the server running while using the app.

## Fresh installation

Python 3.11 or newer is required. From this directory:

```powershell
python -m venv .venv2
.\.venv2\Scripts\python.exe -m pip install -r BriefReady_MVP\requirements.txt
.\start.ps1
```

Linux/macOS: create a virtual environment, install `BriefReady_MVP/requirements.txt`, then run `python -m uvicorn app:app --app-dir BriefReady_MVP --host 127.0.0.1 --port 8010` using that environment.

For AI, configure `GEMINI_API_KEY` in the server environment using your local secret manager or hosting dashboard. The app does not automatically read `.env` files. `GEMINI_MODEL` defaults to `gemini-3.1-flash-lite`. Never put a key in frontend code, source control or chat. Enable **Use Gemini** in intake to consent to remote processing. With it disabled, analysis uses local rules even with a configured key. Each result reports actual provider status and fallback mode.

## Judge walkthrough

**Free hosting: first load may take about 60 seconds.** Let the app finish waking before starting the walkthrough.

1. Load the synthetic sample and analyse it. Review the original request and Confirmed, Unclear and Missing items.
2. Inspect the graph; drag, zoom and filter. Simulate catalogue/checkout interpretations where offered. Simulations never approve features.
3. Record answers, apply them, and manually review statuses. Edit requirements and acceptance criteria. Copy the brief or checklist.
4. Review the INR 30,000 baseline and revision terms. Record a demonstration approval only: the sample is synthetic, not a real client agreement. Unresolved decisions remain pending.
5. Compare the preloaded request. Auth, cart and payments are potential expansions: absence alone does not establish exclusion. Review them as Scope expansion for the example; review the colour change as Included revision. Record review reasons.
6. Select auth (5,000), cart (4,000) and payment (7,000). Calculate **INR 46,000**. A 10% discount on additional work produces **INR 44,400**. Approved price changes only after approval is recorded.
7. Record the demonstration approval, inspect history, refresh and export JSON. Alternatively, record a rejection without changing agreed scope or price.

## Testing

```powershell
.\.venv2\Scripts\python.exe -m pip install -r BriefReady_MVP\requirements-dev.txt
.\.venv2\Scripts\python.exe -m playwright install chromium
cd BriefReady_MVP
$env:BRIEFREADY_E2E = '1'
..\.venv2\Scripts\python.exe -m pytest -q --junitxml=test-results/junit.xml
```

If a sandbox redirects Playwright's cache, set `PLAYWRIGHT_BROWSERS_PATH` to the installation cache. Backend-only: `python -m pytest -q -m 'not e2e'`. Tests disable live AI; `tests/probe_gemini.py` is the separate opt-in live probe.

See [status](BriefReady_MVP/ROUND2_STATUS.md), [test report](BriefReady_MVP/TEST_REPORT.md), [architecture](BriefReady_MVP/ARCHITECTURE.md), [deployment](BriefReady_MVP/DEPLOYMENT.md), [Round 3 plan](BriefReady_MVP/ROUND3_PLAN.md), and [contributions](BriefReady_MVP/CONTRIBUTIONS.md).

## Limits

See [the complete 24-area feature audit](BriefReady_MVP/FEATURE_AUDIT.md) and [every collected test's expected/actual result](BriefReady_MVP/TEST_CASE_RESULTS.md). The core MVP is working locally, but the entire original proposal is not implemented.

Browser-local guest storage has no accounts, cross-device sync, authenticated sign-off or payments. Round 3 adds expert-assumption information gain, a replay-bound temporal hash chain with external-head checks, and cumulative scope/impact views. These do not approve work or change pricing. Priors are not independently calibrated; source substring checks establish traceability, not entailment. Canonical/curated matching stays limited, with no embeddings/NLI or general accuracy benchmark. A fully rewritten local chain needs an externally retained head to detect; hashing is not client authentication or legal proof. Structural counts/paths never infer effort or money. Readiness and the separate 0–100 priority remain heuristics. Significant AI assistance is disclosed in CONTRIBUTIONS.md.

## Interface preferences and reviewed graph updates

The root opens Overview; workspace links have shareable hash routes and native history. The header offers the three modules and theme control; Appearance and reduced-motion preferences are in the footer. Preferences survive reload independently of project data. Quick guide and graph connections also have readable text alternatives.

After applying an answer, review it in Brief. Mark it Confirmed and explicitly excluded if the client said no. Immediate generated dependencies and questions update; dependent features remain unconfirmed. Older saved analyses without a rule pack show a re-analysis notice. Export before replacing analysis.

See [the upgrade plan](BriefReady_MVP/PREDEPLOYMENT_PLAN.md) and [the upgrade evidence/assessment](BriefReady_MVP/UPGRADE_REPORT.md). The known neutral-negation failure was fixed, but general semantic accuracy remains unproven. Current hosting evidence is in [DEPLOYMENT.md](BriefReady_MVP/DEPLOYMENT.md).

## Current design

Open http://127.0.0.1:8010/?design=editorial#overview. Black/gold is the default. Footer Appearance offers petrol/copper, oxblood/parchment and a reduced-motion option. The header contains only the three modules and theme control; Request/Decisions/Brief are contextual workspace steps. Headings/body use locally served Newsreader and Instrument Sans. See [DESIGN_REVISION.md](BriefReady_MVP/DESIGN_REVISION.md) for details. Earlier purple-theme notes describe the previous design.


Verified workspace import is now available in History with preview, backup, explicit replacement and read-only refusal for broken/unknown chains. See [the integrity contract](BriefReady_MVP/INTEGRITY_FORMAT.md) and [import validation](BriefReady_MVP/WORKSPACE_IMPORT_VALIDATION.md). This is local integrity work; no public deployment was changed.


The [offline clarification evaluation](evaluation/RESULTS.md) now covers 32 AI-labelled synthetic projects with a frozen 16/16 development/held-out split. Run `.\.venv2\Scripts\python.exe evaluation\run_eval.py` from this checkout. It reports misses and regressions, not a general accuracy claim; product rules, priors, ranking and UI were unchanged.
