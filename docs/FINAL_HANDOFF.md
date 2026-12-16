# BriefReady 0.5.2 - Final handoff

Source version: **0.5.2**. Live URL: https://briefready-mvp.onrender.com. Hosted deployment for this project is manual on its free-tier Render service. At review time open [/openapi.json](https://briefready-mvp.onrender.com/openapi.json) and read **info.version**; do not infer the hosted version from source, a push, or an earlier observation. This task does not contact or poll the live site. **CI not checked by this task; result TO BE CONFIRMED.**

Latest local full suite: **273/273 passed, zero failures/errors/skips (JUnit 597.38s)** with BRIEFREADY_E2E=1. The preceding unchanged 0.5.1 baseline passed **272/272**; that is historical local evidence, not CI or a hosted check.

## Product and user journey

BriefReady helps freelance developers preserve a client's request, clarify decisions, record reviewed scope, compare later changes and explain a manually reviewed quotation. It combines a FastAPI API with vanilla JavaScript, local CSS/SVG and a browser-local guest workspace. It has no project database, account requirement, shared storage or payment processor. It is English-first with INR pricing.

1. Click **Start guided example** and follow the seven-step walkthrough, or give your own project a name and paste an anonymised request. Click Analyse yourself; loading the example is an unsaved draft, not a baseline or quotation. Browser Gemini consent is off by default; direct API callers must send use_ai=false for rules-only extraction.
2. Inspect exact source quotations, Confirmed/Unclear/Missing records, exclusions and graph connections. Source offsets count Unicode code points; highlighting safely handles JavaScript UTF-16.
3. Explore hypothetical interpretations and record clarification answers. Review answers separately. Planning review changes the next-question queue, not agreed scope or price.
4. Review the brief, acceptance criteria and commercial terms. Explicitly record the user's account of agreement to save a baseline. Unresolved decisions can remain pending; this is not independently authenticated client approval.
5. Compare a new request in ScopeGuard. Review operations, possible matches, classification, source basis and pending drift. The plain-text guide suggests login/cart/card payments/extra pages as Scope expansion and colour as Included revision for the fictional example; the app does not select them. An extra generic Additional request may stay Unclear and uncharged. Uncertain matches stay Unclear; unresolved classifications still block approval.
6. Use ScopePrice to select reviewed extras and calculate a quotation from configured amounts/hours/rates using Decimal. Record an explicit approval or rejection. Relevant edits invalidate stale quotations; rejected/pending proposals stay outside approved totals.
7. In History, inspect lineage, verify the chain, copy/download its head outside this browser, review scope tabs, and export or explicitly import a verified workspace. Export before clearing browser data or downgrading.

## 1. Probabilistic clarification - implemented

Catalogue and booking scenario models use labelled expert-assumption priors and conditional information gain in bits to explain relevant next questions. The separate 0-100 impact heuristic is not a probability. The user can defer a question, override the next question, choose Other/undecided or select deterministic fallback. Answers and planning reviews have separate retained records. Inactive branches stop constraining the model without deleting historical answers.

The enquiry-availability policy fix retains availability until its own recorded answer is reviewed as resolved or explicitly irrelevant. Recording an answer alone or confirming without an answer cannot silently resolve it. This off-model prompt uses the existing deterministic fallback. Priors and ranking formulas were not tuned.

Limit: these are small, curated scenario models with uncalibrated assumptions; no general language accuracy, independent real-client savings or calibrated confidence is claimed.

## 2. Temporal evidence integrity - implemented

Stable UUID requirement identities persist across wording changes, removal/re-addition and reviewed links. Original messages, exact source spans, recorded answers, reviewed decisions, approved versions and supersession remain separate. Browser saves append schema-versioned, canonical SHA-256 event/state commitments atomically with the guest state. Verification reports a first broken event or invalid payload where possible. Canonical bytes and optional-field vectors are specified in INTEGRITY_FORMAT.md.

History shows/copies the chain head and supports an external checkpoint. JSON import previews the project, version/event counts, head and verification result before explicit replacement, with a backup offer. Broken/unknown chains are read-only; no silent repair, re-hash or reordering occurs. Supported old pre-chain exports require explicit migration opt-in and remain labelled unverified. Size, schema, unsafe/extra fields, non-finite data and stale replacement are checked.

Limit: hashing checks local consistency only. It does not authenticate a client, establish a trusted timestamp or confer legal admissibility. Consistent suffix truncation or full rewrite/re-hash can pass without a previously retained external checkpoint. An ancestor anchors its prefix only. Legacy migration does not verify the earlier history; browser access can delete or rewrite all data.

## 3. Cumulative scope drift and downstream impact - implemented

History has Original -> Latest approved, Latest approved -> Pending, and History tabs with keyboard arrows/Home/End. Stable-ID deltas distinguish additions, removals, changed wording/criteria, exclusions and unresolved matches. Net counts are separate from approved transition events: an add/remove reversal can be zero net and two events. Reload reconstructs views from stored versions. Pending, approved and hypothetical states use text/icons and different border patterns, not colour alone.

Downstream paths use stored versioned domain dependencies, cycle-safe traversal, active/excluded/uncertain gates and source/rule basis per effect. A removed root uses its former dependencies. Pending, rejected and hypothetical views do not change approved totals. No graph count estimates price, effort or duration.

Limit: curated dependencies are review prompts, not complete causal coverage or a general semantic matcher. Uncertain identity stays unresolved; all commercial approval and money calculations remain separate.

## Evaluation and reliability evidence

The offline package has 32 AI-labelled synthetic projects with unchanged 16/16 original split membership. Labels were authored by Codex, without confirmed independent human review. The former held-out set informed one later availability fix and is **no longer a clean test**. After-fix runs are diagnostic, not independent validation. Original cases, labels, manifest and first raw results are preserved; three new regression projects sit outside both splits.

| Split, new planner | Before questions / missed / errors | After questions / missed / errors |
| --- | --- | --- |
| Development | 57 / 12 / 0 | 58 / 12 / 1 |
| Former held-out | 46 / 23 / 8 | 48 / 22 / 9 |

The named-slot availability miss was corrected, with extra questions and labelled errors on other original enquiry labels. No further tuning or relabelling followed that inspection. Probability scores apply only to modelled forecasts actually used; small synthetic, correlated samples do not establish population calibration. Equal/worse categories in the detailed report compare with the frozen old checklist, not necessarily with the before-fix planner.

Latest local full suite: **273/273 passed, zero failures/errors/skips (JUnit 597.38s)** with BRIEFREADY_E2E=1. The preceding unchanged 0.5.1 baseline passed **272/272**; that is historical local evidence, not CI or a hosted check. Tests cover tampering, checkpoint limits, verified import/refusal/migration, Unicode spans, stale writes, commercial isolation, drift reversals/reload, guide state/action isolation and scripted keyboard/contrast/touch/reduced-motion states. Local tests do not establish hosted behavior, independent accuracy or a judge score. See BriefReady_MVP/TEST_REPORT.md for the current run and explicitly archived historical counts.

## Consolidated limits

1. Priors are expert assumptions, not independently calibrated probabilities; the heuristic remains a heuristic.
2. Evaluation is AI-labelled and the former held-out set is no longer clean. No confirmed outside validation or general accuracy claim exists.
3. Hashes do not authenticate a client, supply trusted time or establish legal admissibility.
4. Consistent truncation/full rewrite requires an externally retained checkpoint; later extensions beyond an ancestor remain local.
5. Legacy history is unverified; migration does not authenticate the past.
6. Dependency/matching coverage is curated and incomplete; structural paths never infer effort or money.
7. Docker image build/run is unverified locally because the engine was unavailable. Static configuration and pin checks do not establish CI or container execution.
8. Accessibility evidence is scripted Chromium only, not full WCAG, assistive-technology or cross-browser certification.

Guest durability, quotas, browser access and device loss remain practical limits. No accounts, cross-device sync, independently authenticated sign-off, invoices, taxes or payments were added.

## Team and AI Assistance

Team member names and actual contributions: **TO BE CONFIRMED**. No human implementation, validation, presentation or deployment credit is inferred from an earlier planned role or commit identity.

- Claude (Anthropic): prompt-writing and review assistant for planning and auditing.
- Codex: implementation, tests and documentation.
- Gemini: optional extraction at runtime, subject to browser consent and provider availability; never the pricing or approval authority.

No independent human validation is recorded yet. Automated tests and HTTP probes do not fill reviewer or outside-tester fields.

Label review - reviewer name: **TO BE CONFIRMED**; cases actually reviewed: **TO BE CONFIRMED**; agreement yes/no per case: **TO BE CONFIRMED**; suggestions and dates: **TO BE CONFIRMED**. The eight IDs prelisted in LABEL_REVIEW.md are a review queue, not completed reviews.

Outside testers - count: **TO BE CONFIRMED**; identities/roles: **TO BE CONFIRMED**; confusion, likes and use intent: **TO BE CONFIRMED**; dates: **TO BE CONFIRMED**. TESTER_NOTES.md contains the four tasks and no invented results or quotations.

## Roadmap after Round 3

Items: **TO BE CONFIRMED**. Owners: **TO BE CONFIRMED**. Target dates: **TO BE CONFIRMED**. No post-Round-3 commitment was supplied; the remaining limits are not automatically scheduled work.

## Release truth and operations

Source version: **0.5.2**. Live URL: https://briefready-mvp.onrender.com. Hosted deployment for this project is manual on its free-tier Render service. At review time open [/openapi.json](https://briefready-mvp.onrender.com/openapi.json) and read **info.version**; do not infer the hosted version from source, a push, or an earlier observation. This task does not contact or poll the live site. **CI not checked by this task; result TO BE CONFIRMED.**

After publishing source, the owner triggers deployment manually in Render, waits for its build, then checks /openapi.json info.version and optionally runs the existing smoke checker. A repository version or passing local test is not deployment proof. No current hosted version, deployed Git SHA, live AI inference or green CI is claimed here.

The existing native service uses BriefReady_MVP, pinned requirements, Uvicorn and /health. Docker and CI definitions still target the same files/pins; actual execution is not inferred. Export guest data and retain its head outside the browser before release or downgrade. A deployment rollback does not restore browser-local data. No new infrastructure, account or database is required. The release checklist provides manual deployment/review and cautious historical rollback instructions.

## Reading and proof index

- [README.md](../README.md): current version, features, limits and open confirmation fields.
- [ARCHITECTURE.md](../BriefReady_MVP/ARCHITECTURE.md): implemented ownership and boundaries.
- BriefReady_MVP/TEST_REPORT.md: latest local run and new-test proof; TEST_CASE_RESULTS.md retains the earlier case ledger, with 154/130-case figures explicitly historical.
- evaluation/RESULTS.md and after_fix/results.json: preserved before/after diagnostic evidence; run python evaluation/run_eval.py with existing development dependencies for a rerun.
- CLARIFICATION_METHOD.md, INTEGRITY_FORMAT.md and SCOPE_DRIFT_METHOD.md: probability, byte-format, trust, counting and dependency limits.
- [DEMO_SCRIPT.md](DEMO_SCRIPT.md): three-minute fictional-data demonstration with a limit per improvement.
- [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md): manual deployment/review and rollback commands; CI was not checked by this task.
- evaluation/LABEL_REVIEW.md and docs/TESTER_NOTES.md: review/testing records awaiting real facts.
- [DOCS_TRUTH_PASS.md](DOCS_TRUTH_PASS.md): disposition of all 17 audited stale claim groups.
- [Historical handoff source](history/HANDOFF_2026-12-14.txt): original source retained beneath a dated historical banner. It must not be used as current feature status.

Canonical source for this handoff is docs/FINAL_HANDOFF.md; its PDF, when generated with existing tooling, is a reading copy of that source.
