# BriefReady 0.5.0

> **Review in 3 minutes**
>
> Live URL: [briefready-mvp.onrender.com](https://briefready-mvp.onrender.com). **Hosted version 0.5.0 confirmed by the live checker: health, version and rules-only analysis all PASS.**
>
> 1. **History -> Verify chain**: use **Verify workspace** with an externally retained head.
> 2. **History -> Drift tabs**: compare Original -> Latest approved, Latest approved -> Pending, and History.
> 3. **Questions -> why this is next**: in BriefReady -> Decisions, expand the information-gain or priority explanation.
>
> Follow [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md). Local fallback: run `.\start.ps1 -Port 8011`, then open http://127.0.0.1:8011.

Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation.

Last complete local preflight: **258/258 passed**, zero failures/errors/skips (pytest **410.10s**, one existing dependency warning). That is retained evidence from the preceding release task; the full suite was not rerun for this documentation-only update. Application and test files remain unchanged.

- **Probabilistic clarification:** explains next questions using labelled expert assumptions, separate answer review and deterministic fallback; enquiry availability remains open until its own answer is reviewed.
- **Temporal evidence integrity:** preserves stable identities and source/answer/review lineage, verifies the SHA-256 event/state chain, and previews/verifies JSON import before explicit replacement.
- **Cumulative scope drift:** separates original-to-approved, approved-to-pending and history, with net/event counts and source-backed downstream review paths.

Start `./start.ps1 -Port 8011` and open http://127.0.0.1:8011. Follow [the final handoff](docs/FINAL_HANDOFF.md), [three-minute demo](docs/DEMO_SCRIPT.md), [release checklist](docs/RELEASE_CHECKLIST.md) and [release validation](BriefReady_MVP/RELEASE_VALIDATION.md). The longer [Round 3 demo](BriefReady_MVP/ROUND3_DEMO.md) retains additional examples.

BriefReady helps freelance web developers turn client messages into reviewed briefs, compare later requests with agreed scope, and propose itemised prices for additional work.

The app uses HTML/CSS/JavaScript, FastAPI, Pydantic, NetworkX and optional server-side Gemini. No registration or database is needed for the guest demo.

Public URL: [briefready-mvp.onrender.com](https://briefready-mvp.onrender.com). Source: [NerdyBanana/BriefReady](https://github.com/NerdyBanana/BriefReady). Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation. Older hosting evidence in DEPLOYMENT.md is historical. Free hosting can take about a minute to wake; this is not a latency guarantee.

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

## Known Limits

1. Priors are expert-set assumptions, not learned confidence or independently calibrated probabilities. The separate 0-100 heuristic is never a probability.
2. Evaluation cases are AI-labelled synthetic projects without independent human review. The held-out set informed one later availability fix and is no longer clean; reruns do not establish general accuracy or real-user savings.
3. Hashing checks local consistency; it does not authenticate a client, supply trusted time or establish legal admissibility.
4. Consistent suffix truncation and full rewrite/re-hash require a previously retained external checkpoint to detect. An ancestor anchors only its prefix; later events remain local.
5. Pre-chain legacy history is explicitly unverified. Migration cannot retrospectively authenticate earlier records.
6. Matching and dependency coverage are curated and incomplete. Uncertain matches stay Unclear; structural counts and paths do not estimate effort or money.
7. The 0.5.0 Docker image build/run is unverified locally because the engine was unavailable. Static configuration/pin checks do not prove container execution or green CI.
8. Accessibility checks are scripted Chromium checks of exercised states, not comprehensive WCAG, screen-reader or cross-browser certification.

Storage remains browser-local guest: no accounts, cross-device sync, independently authenticated sign-off or payment collection. An answer, drift view or impact path never approves work, creates charges or changes price; the existing Decimal engine remains separate. The [feature audit](BriefReady_MVP/FEATURE_AUDIT.md) contains additional historical scope notes. The [case ledger](BriefReady_MVP/TEST_CASE_RESULTS.md) identifies the current 258-case run separately from preserved 154/130-case historical records.

## Interface preferences and reviewed graph updates

The root opens Overview; workspace links have shareable hash routes and native history. The header offers the three modules and theme control; Appearance and reduced-motion preferences are in the footer. Preferences survive reload independently of project data. Quick guide and graph connections also have readable text alternatives.

After applying an answer, review it in Brief. Mark it Confirmed and explicitly excluded if the client said no. Immediate generated dependencies and questions update; dependent features remain unconfirmed. Older saved analyses without a rule pack show a re-analysis notice. Export before replacing analysis.

See the historical [upgrade plan](BriefReady_MVP/PREDEPLOYMENT_PLAN.md) and [upgrade assessment](BriefReady_MVP/UPGRADE_REPORT.md). General semantic accuracy remains unproven. [DEPLOYMENT.md](BriefReady_MVP/DEPLOYMENT.md) records historical hosting evidence; current live URL check and CI result remain **TO BE CONFIRMED**.

## Current design

Open http://127.0.0.1:8010/?design=editorial#overview. Black/gold is the default. Footer Appearance offers petrol/copper, oxblood/parchment and a reduced-motion option. The header contains only the three modules and theme control; Request/Decisions/Brief are contextual workspace steps. Headings/body use locally served Newsreader and Instrument Sans. See [DESIGN_REVISION.md](BriefReady_MVP/DESIGN_REVISION.md) for details. Earlier purple-theme notes describe the previous design.


Verified workspace import is now available in History with preview, backup, explicit replacement and read-only refusal for broken/unknown chains. See [the integrity contract](BriefReady_MVP/INTEGRITY_FORMAT.md) and [import validation](BriefReady_MVP/WORKSPACE_IMPORT_VALIDATION.md). This is implemented local integrity work; the fresh live check now observes **0.5.0**. Import behaviour is covered by the local tests; this HTTP smoke check did not exercise the hosted import UI.


The [offline evaluation](evaluation/RESULTS.md) uses 32 AI-labelled synthetic projects with unchanged original 16/16 split membership and labels. The former held-out set informed **one later enquiry-availability policy fix**, so it is **no longer a clean test**. New-arm held-out **questions / missed decisions / labelled errors: 46 / 23 / 8 before -> 48 / 22 / 9 after**; development **57 / 12 / 0 -> 58 / 12 / 1**. One miss was corrected at the cost of extra questions and labelled errors. Original raw results remain preserved; three new regression projects are outside both splits. Priors and ranking formulas were not changed. Run `.\.venv2\Scripts\python.exe evaluation\run_eval.py` for a diagnostic rerun, not independent validation.

## Team and AI Assistance

Team member names and actual contributions: **TO BE CONFIRMED**. No completed human work is attributed from planned roles or commit identity alone.

- Claude (Anthropic): prompt-writing and review assistant for planning and auditing.
- Codex: implementation, tests and documentation.
- Gemini: optional extraction at runtime; it does not set prices or approve work.

Label reviewer, cases actually reviewed, agreement per case, suggestions and review dates: **TO BE CONFIRMED** in [LABEL_REVIEW.md](evaluation/LABEL_REVIEW.md).
Outside tester count, identity/role, confusion, likes, use intent and dates: **TO BE CONFIRMED** in [TESTER_NOTES.md](docs/TESTER_NOTES.md).
No independent human validation is recorded yet; automated regression and API checks are not outside testers or label review.
See [contribution disclosure](BriefReady_MVP/CONTRIBUTIONS.md); earlier planned responsibilities remain historical, not verified contributions.

## Roadmap

Post-Round-3 items: **TO BE CONFIRMED**. Owners: **TO BE CONFIRMED**. Target dates: **TO BE CONFIRMED**. No new roadmap commitment was supplied.
