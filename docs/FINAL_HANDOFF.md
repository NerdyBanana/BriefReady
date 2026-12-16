# BriefReady 0.5.0 - Final handoff

Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation.

Last complete local preflight: **258/258 passed**, zero failures/errors/skips (pytest **410.10s**, one existing dependency warning). That is retained evidence from the preceding release task; the full suite was not rerun for this documentation-only update. Application and test files remain unchanged. No push, deployment or merge is performed to change application code in this documentation-only task.

## Product and user journey

BriefReady helps freelance developers preserve a client's request, clarify decisions, record reviewed scope, compare later changes and explain a manually reviewed quotation. It combines a FastAPI API with vanilla JavaScript, local CSS/SVG and a browser-local guest workspace. It has no project database, account requirement, shared storage or payment processor. It is English-first with INR pricing.

1. Give the project a name, paste an anonymised request and analyse it. Browser Gemini consent is off by default; direct API callers must send use_ai=false for rules-only extraction.
2. Inspect exact source quotations, Confirmed/Unclear/Missing records, exclusions and graph connections. Source offsets count Unicode code points; highlighting safely handles JavaScript UTF-16.
3. Explore hypothetical interpretations and record clarification answers. Review answers separately. Planning review changes the next-question queue, not agreed scope or price.
4. Review the brief, acceptance criteria and commercial terms. Explicitly record the user's account of agreement to save a baseline. Unresolved decisions can remain pending; this is not independently authenticated client approval.
5. Compare a new request in ScopeGuard. Review operations, possible matches, classification, source basis and pending drift. Uncertain matches stay Unclear.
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

Last complete suite: 258 passed with BRIEFREADY_E2E=1, including the original 242 cases plus 16 new checks for availability review, release checking, secret-scan behaviour and newline portability. Tests include tampering, checkpoint limits, verified import/refusal/migration, Unicode spans, stale writes, commercial isolation, drift reversals/reload, and visible Round 3 keyboard/contrast/touch/reduced-motion states. This is local regression evidence, not a judge-score guarantee. The complete current case ledger and fresh documentation-only rerun are linked from TEST_REPORT.md.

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

Live URL: https://briefready-mvp.onrender.com. The user confirmed hosted OpenAPI info.version **0.5.0** on **16 December 2026**. The fresh automated check at **2026-12-16T14:51:14.079067+00:00** also observed exact version **0.5.0**: health **PASS**; version 0.5.0 **PASS**; synthetic analyze with use_ai=false **PASS**. **CI not checked by this task.** This is a rules-only HTTP smoke check, not Gemini inference, a hosted UI audit or independent human validation.

Historical release watch: the earlier 15-minute watch observed a healthy 0.4.0 service and no rollback was used. The fresh 0.5.0 observation above supersedes that earlier pending/unverified hosted-version status; it does not rewrite the earlier observation. The exact deployed Git commit and CI result were not inspected; no green CI result is claimed.

The existing Render native service uses BriefReady_MVP, pinned requirements, Uvicorn and /health. Docker and CI definitions still target the same files/pins; their live execution is not inferred. The release checklist records the source pushes, current confirmed 0.5.0 HTTP checks, earlier watch as history, and unused rollback procedure. Export guest data and keep the head outside the browser before release or downgrade. No new infrastructure, account or database is required.

## Reading and proof index

- [README.md](../README.md): current version, features, limits and open confirmation fields.
- [ARCHITECTURE.md](../BriefReady_MVP/ARCHITECTURE.md): implemented ownership and boundaries.
- BriefReady_MVP/TEST_REPORT.md and TEST_CASE_RESULTS.md: latest local run and complete case ledger; old 154/130-case figures are historical.
- evaluation/RESULTS.md and after_fix/results.json: preserved before/after diagnostic evidence; run python evaluation/run_eval.py with existing development dependencies for a rerun.
- CLARIFICATION_METHOD.md, INTEGRITY_FORMAT.md and SCOPE_DRIFT_METHOD.md: probability, byte-format, trust, counting and dependency limits.
- [DEMO_SCRIPT.md](DEMO_SCRIPT.md): three-minute fictional-data demonstration with a limit per improvement.
- [RELEASE_CHECKLIST.md](RELEASE_CHECKLIST.md): recorded release observations and owner commands; CI was not checked by this task.
- evaluation/LABEL_REVIEW.md and docs/TESTER_NOTES.md: review/testing records awaiting real facts.
- [DOCS_TRUTH_PASS.md](DOCS_TRUTH_PASS.md): disposition of all 17 audited stale claim groups.
- [Historical handoff source](history/HANDOFF_2026-12-14.txt): original source retained beneath a dated historical banner. It must not be used as current feature status.

Canonical source for this handoff is docs/FINAL_HANDOFF.md; its PDF, when generated with existing tooling, is a reading copy of that source.
