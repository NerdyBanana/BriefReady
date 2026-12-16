# BriefReady 0.5.2

> **Review in 3 minutes**
>
> Live URL: [briefready-mvp.onrender.com](https://briefready-mvp.onrender.com). Click **Start guided example** and follow the walkthrough; click Analyse yourself with Gemini OFF.
>
> - **History -> Verify chain:** click Verify workspace and keep the copied head outside this browser.
> - **History -> Drift tabs:** inspect Original -> Latest approved, Latest approved -> Pending, and History.
> - Exact clicks and limits: [docs/DEMO_SCRIPT.md](docs/DEMO_SCRIPT.md).
> - Local fallback: `.\start.ps1 -Port 8011`, then http://127.0.0.1:8011.
>
> If the page is slow, free hosting is waking up (~60 seconds).

Source version: **0.5.2**. Live URL: https://briefready-mvp.onrender.com. Hosted deployment for this project is manual on its free-tier Render service. At review time open [/openapi.json](https://briefready-mvp.onrender.com/openapi.json) and read **info.version**; do not infer the hosted version from source, a push, or an earlier observation. This task does not contact or poll the live site. **CI not checked by this task; result TO BE CONFIRMED.**

Latest local full suite: **273/273 passed, zero failures/errors/skips (JUnit 597.38s)** with BRIEFREADY_E2E=1. The preceding unchanged 0.5.1 baseline passed **272/272**; that is historical local evidence, not CI or a hosted check.

The guided example loads an **unsaved working draft** with no analysis, baseline, approval or quotation until its action is clicked. Progress uses a separate key, outside the workspace and chain. Export existing work before replacing it. Reload before the first explicit analysis/save can lose a draft; start the example again to restore its text.

- **Probabilistic clarification:** explains next questions using labelled expert assumptions, separate answer review and deterministic fallback; enquiry availability remains open until its own answer is reviewed.
- **Temporal evidence integrity:** preserves stable identities and source/answer/review lineage, verifies the SHA-256 event/state chain, and previews/verifies JSON import before explicit replacement.
- **Cumulative scope drift:** separates original-to-approved, approved-to-pending and history, with net/event counts and source-backed downstream review paths.

Start `./start.ps1 -Port 8011` and open http://127.0.0.1:8011. Follow [the final handoff](docs/FINAL_HANDOFF.md), [three-minute demo](docs/DEMO_SCRIPT.md), [release checklist](docs/RELEASE_CHECKLIST.md) and [release validation](BriefReady_MVP/RELEASE_VALIDATION.md). The longer [Round 3 demo](BriefReady_MVP/ROUND3_DEMO.md) retains additional examples.

BriefReady helps freelance web developers turn client messages into reviewed briefs, compare later requests with agreed scope, and propose itemised prices for additional work.

The app uses HTML/CSS/JavaScript, FastAPI, Pydantic, NetworkX and optional server-side Gemini. No registration or database is needed for the guest demo.

Source: [NerdyBanana/BriefReady](https://github.com/NerdyBanana/BriefReady). [Release checklist](docs/RELEASE_CHECKLIST.md) describes the owner's manual Render deployment and review; no hosted version is asserted here.

## Start on this computer

```powershell
.\start.ps1
```

Open http://127.0.0.1:8010, click **Start guided example**, then follow the walkthrough. **Or load the original sample** remains a secondary option; **Start a project brief** opens a blank intake. The existing `.venv2` contains the app and QA dependencies. Keep the server running while using the app.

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

1. Click **Start guided example**: the exact detailed Boutique Website message loads with Gemini OFF. Click **Analyse request**; inspect source quotes and the graph.
2. In **Decisions**, open why the next question is ranked there, note labelled assumptions and Defer, and record an answer. Answers remain separate from reviewed agreement.
3. In **Brief**, review the deliverables and terms, tick the agreement box, and click **Save approved baseline**. This is a fictional demonstration, not client authentication.
4. In **ScopeGuard**, click **Load example change request** then **Analyse changes**. Review every tentative classification and the extra unresolved Additional request row; no suggested change is approved.
5. In **ScopePrice**, review each amount and select only agreed extras, then explicitly calculate. Record demonstration approval only after checking scope and price.
6. In **History**, verify the workspace, copy the head outside the browser, and inspect all three drift tabs. Hide, expand or restart the guide without changing the workspace.

Observed rules-only output for the exact detailed request: **3 Confirmed / 5 Unclear / 7 Missing**, with scenario comparison available. Top questions: online purchase versus browsing; agreed budget; exact launch date/review milestones. Approximate budget and festive-season timing do not settle precise terms.

The exact change produces **six unresolved proposals**: Additional request = Unclear; authentication, cart, payments, design and pages = Potential scope expansion. Before manual review: pending 0 additions/removals/modifications/exclusions and 6 unresolved; approved net 0. The ScopeGuard guide offers example choices as plain text only: login/cart/card payments/extra pages as Scope expansion, colour as Included revision. A generic Additional request may remain Unclear and uncharged; unresolved items still block approval. No classification or charge is auto-selected. The generic acknowledgement row and conservative design suggestion need manual review; they are not hardcoded away. The page amount is a fixed reviewed line item, not a per-page automatic calculation.

The **original** secondary sample, original text and original rates remain unchanged. Its auth/cart/payment example still totals **INR 46,000**, or **INR 44,400** with a 10% discount on additional work. This differs from the detailed example with extra page work. See the demo script for explicit fictional review choices; no result is forced by the guide.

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
7. The Docker image build/run is unverified locally because the engine was unavailable. Static configuration/pin checks do not prove container execution or green CI.
8. Accessibility checks are scripted Chromium checks of exercised states, not comprehensive WCAG, screen-reader or cross-browser certification.

Storage remains browser-local guest: no accounts, cross-device sync, independently authenticated sign-off or payment collection. An answer, drift view or impact path never approves work, creates charges or changes price; the existing Decimal engine remains separate. The [feature audit](BriefReady_MVP/FEATURE_AUDIT.md) contains additional historical scope notes. The [case ledger](BriefReady_MVP/TEST_CASE_RESULTS.md) identifies the preceding 258-case run separately from preserved 154/130-case historical records.

## Interface preferences and reviewed graph updates

The root opens Overview; workspace links have shareable hash routes and native history. The header offers the three modules and theme control; Appearance and reduced-motion preferences are in the footer. Preferences survive reload independently of project data. Quick guide and graph connections also have readable text alternatives.

After applying an answer, review it in Brief. Mark it Confirmed and explicitly excluded if the client said no. Immediate generated dependencies and questions update; dependent features remain unconfirmed. Older saved analyses without a rule pack show a re-analysis notice. Export before replacing analysis.

See the historical [upgrade plan](BriefReady_MVP/PREDEPLOYMENT_PLAN.md) and [upgrade assessment](BriefReady_MVP/UPGRADE_REPORT.md). General semantic accuracy remains unproven. [DEPLOYMENT.md](BriefReady_MVP/DEPLOYMENT.md) records historical hosting evidence; check current hosted **info.version** at review time after manual deployment; CI remains **not checked by this task**.

## Current design

Open http://127.0.0.1:8010/?design=editorial#overview. Black/gold is the default. Footer Appearance offers petrol/copper, oxblood/parchment and a reduced-motion option. The header contains only the three modules and theme control; Request/Decisions/Brief are contextual workspace steps. Headings/body use locally served Newsreader and Instrument Sans. See [DESIGN_REVISION.md](BriefReady_MVP/DESIGN_REVISION.md) for details. Earlier purple-theme notes describe the previous design.


Verified workspace import is now available in History with preview, backup, explicit replacement and read-only refusal for broken/unknown chains. See [the integrity contract](BriefReady_MVP/INTEGRITY_FORMAT.md) and [import validation](BriefReady_MVP/WORKSPACE_IMPORT_VALIDATION.md). This is implemented local integrity work. Import behaviour is covered by local tests; hosted behavior and version require review after manual deployment, not inference from source.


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
