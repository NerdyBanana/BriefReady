16 December 2026 - **Historical: superseded by 0.5.0, see README** (../../README.md). Original dated claims below are retained as historical evidence, not current version, feature, test-count, CI or live-release status.

# Implemented architecture

Local release metadata is **0.5.0** on main as of 16 December 2026. Runtime/development pins and hosting/container/CI configuration remain unchanged; see [release validation](../../BriefReady_MVP/RELEASE_VALIDATION.md) and [owner checklist](../RELEASE_CHECKLIST.md). The 0.4.x references below are dated historical baselines, not a claim about the prepared version or live hosting.

## Task 6 enquiry availability review (16 December 2026)

Only the enquiry branch's availability pruning is overridden in Clarifier.sync: it retains the prompt until its own recorded answer has status review or an answer-linked planning review. Explicitly irrelevant answers use the existing Confirmed/excluded review; resolved answers use Confirmed. Recorded but unreviewed answers stay in the queue; history stays in the existing evidence/chain. Because the prior model has no enquiry/owned-slots scenario, this retained prompt uses the unchanged deterministic fallback, without inventing a probability or changing the priors. No chain, drift or commercial engine changes occur. The reused evaluation set informed this fix and is no longer a clean test; original labels/raw results are preserved alongside diagnostic after-fix data.

## Task 5 presentation boundary (16 December 2026)

`static/round3-views.js` wraps the existing render functions and projects the existing `ScopeDrift.evaluate()` result into three ARIA tabs: original-to-approved, approved-to-pending, and history. It totals structural deltas from existing approved transitions separately from the original-to-latest net diff. No workspace fields are added or saved; reload reconstructs counts from versions, and uncertain/stale results retain the engine's labels. Source/rule basis is preserved, with textual/icons and solid/dashed/double borders distinguishing approved, pending and hypothetical states.

`static/service-notice.js` loads before app.js and delegates the first same-origin health fetch unchanged; round3-views.js delegates the first existing workspace API operation through the same five-second notice helper. It observes completion without changing timeouts, retries, request bodies or commercial handlers. A polite status notice clears on completion and does not move focus. It cannot run before page scripts arrive. `static/round3-views.css` supplies touch/focus/contrast/reduced-motion overrides, including readable non-selected graph nodes. Core app, chain, ranking and pricing sources are unchanged. See [validation](../../BriefReady_MVP/VISIBLE_GAPS_VALIDATION.md) and [demo](../DEMO_SCRIPT.md).

## Round 3 identity foundation (14 December 2026)

`static/round3.js` owns browser-only stable identity and exact source utilities. Requirement UUIDs (`rid`) persist across versions, edits and reviewed same-key links. Sources and recorded answers have their own IDs. Existing display IDs and domain keys retain their roles; unmatched custom wording is never automatically merged. Legacy exact-key identity migration does not authenticate earlier records. Source highlighting validates Python code-point spans and converts them safely for JavaScript UTF-16. `/api/compare` accepts optional bounded rid/source_id metadata; pricing is unchanged.

`static/integrity.js` implements version-1 canonical event hashing, state replay and external-head verification. History exposes the head, checkpoint download, read-only export verification and requirement-filtered event lineage. The guest save boundary appends typed source/answer/review/approval/rejection patches without conflating them. Unknown schema or altered state blocks edits. [INTEGRITY_FORMAT.md](../../BriefReady_MVP/INTEGRITY_FORMAT.md) defines exact bytes, migration and trust limits. Historical statements below about missing hashing describe the Round 2 baseline.

`static/clarification.js` adds versioned expert-assumption catalogue/booking models, deterministic answer partitions, conditional entropy/information gain, reviewed scenario branches and labelled heuristic fallback. `app.js` records separate answer and planning-review events. Conditional graph reconciliation occurs at the save boundary so the replayed state matches the visible queue. Source/answer records survive branch changes. [CLARIFICATION_METHOD.md](../../BriefReady_MVP/CLARIFICATION_METHOD.md) documents assumptions, the eight-project synthetic comparison and its limits. Historical statements below about absent probabilistic planning describe Round 2.

`static/drift.js` computes unique stable-ID deltas and read-only pending projections, per-version transitions and deterministic cycle-safe dependency paths. Versions retain their domain pack. Explicit page quantities are structural metadata, invalidated by manual detail edits; the Decimal engine remains unchanged. History and ScopeGuard display distinct approved/pending results, source-backed expandable paths and stale/Unclear states. [SCOPE_DRIFT_METHOD.md](../../BriefReady_MVP/SCOPE_DRIFT_METHOD.md) defines net counting and its limits. Historical statements below about absent cumulative drift describe Round 2.

`static/workspace-import.js` is the import-only strict parser/schema boundary. History stages and verifies a file, requires explicit confirmed replacement, and writes it atomically without calling commercial handlers or appending to verified chains. Modern heads survive round trips; supported pre-chain exports require explicit legacy migration opt-in. See INTEGRITY_FORMAT.md and WORKSPACE_IMPORT_VALIDATION.md.

## Round 2 architecture — historical baseline

Version 0.4.0, 10 December 2026. The Round 3 additions above supersede statements below about unimplemented advanced features.

```mermaid
flowchart LR
    UI[HTML / CSS / JavaScript] --> API[FastAPI / Pydantic]
    UI <--> Local[Browser localStorage]
    API --> Extract[Rules / source checks]
    Extract --> Gemini[Optional Gemini REST]
    Extract --> Graph[NetworkX decision graph]
    API --> Compare[Canonical / alias comparison]
    API --> Price[Decimal pricing]
```

`app.py` serves the static frontend and API. `static/app.js` owns guest state, brief edits, answer evidence, commercial terms, approval/rejection, quote invalidation and export. `static/graph.js` implements SVG drag, pan, zoom, filtering, highlighting and keyboard selection. `static/style.css` supplies responsive layouts. No frontend CDN or build system is needed.

## Actual API

| Route | Behaviour |
| --- | --- |
| GET /health | Service/key/model configuration. `inference_verified=false`: configuration does not establish successful inference. |
| POST /api/analyze | Text (1-10,000 characters), use_ai. Returns requirements, spans, graph, questions, interpretations and actual provider status/mode. |
| POST /api/compare | Text plus reviewed baseline; returns evidence, operation, classification suggestion, reason and match method. |
| POST /api/price | Base, selected classified lines, pricing modes, hours/rates, discount and remaining revisions; returns decimal-string totals and charges. |

Browser remote inference defaults off; the API defaults `use_ai=true`, so direct callers must pass false for local analysis. Request bodies are limited to 256 KiB; Pydantic bounds text/items/money and rejects unexpected fields and non-finite numbers. The server retains no project data; a bounded in-process limiter retains recent AI-request timing per client address.

## Extraction

Rules split clauses, identify aliases/negation and retain unknown text as Unclear. Optional Gemini uses server-side `generateContent`, a flat response schema, low temperature and a 22-second timeout. Pydantic validates the returned JSON. Accepted quotes must be exact contiguous source text. Known features also require an alias in the quote; rules anchor polarity so AI cannot reverse exclusions. Unknown mappings stay Unclear. Rules anchor known features already found, so accepted provider rows are not necessarily distinct additional output rows.

Consolidated evidence retains full context while primary quotes are concise. Source offsets use Unicode code points. Conflicting polarities remain Unclear. NetworkX adds immediate relevant decision dependencies; Missing decisions have no fabricated source. Questions use fixed impact values, a small descendant bonus and elevated conflict priority. No probability, entropy or advanced impact algorithm is implemented.

Provider errors, invalid responses and empty valid extraction preserve rules fallback and visible reason codes. Source checks establish traceability, not general semantic entailment. Current provider implementation reference: [Gemini structured output documentation](https://ai.google.dev/gemini-api/docs/structured-output), consulted 10 December 2026; the live probe verifies this configured model separately.

## State and commercial workflow

Workspace key: `briefready-mvp-v1`. Separate browser profiles/contexts are isolated. Same-origin tabs share one workspace; snapshot comparison and storage events block stale writes. Original text and source evidence are separate from edited details and timestamped user-recorded answers. Applying answers requires status review. Confirmed status/exclusion changes synchronously rebuild immediate domain dependencies in the browser using the server-returned rule pack; approved versions remain separate snapshots. Untouched generated Missing rows can be pruned when no longer relevant. Retained source/manual/answer evidence is not discarded. Completeness is an unweighted Confirmed/non-excluded-item ratio, not the proposed PRD weighted readiness.

V1.0 records reviewed scope, original source and commercial terms. Approval appends successor scope/quote snapshots, preserving older versions. A reviewed removal becomes an excluded record. Rejection records the request/reason without changing scope or price. No hash chain, client authentication or independent integrity exists.

The checklist audit added validation of nested restored data (including graph nodes, evidence and quote charges), a baseline guard against opposite Confirmed polarities, visible evidence for originally Missing decisions, and preservation of existing acceptance criteria through clarification approval. Malformed provider-part containers return a labelled fallback. Final proposed prices are bounded by the supported project-price limit (INR 100,000,000), consistent with future baseline inputs.

Only selected Scope expansion, Major modification or Extra revision lines can charge. Fixed prices are configured values; hourly prices multiply developer-entered hours by the agreed rate. Decimal arithmetic uses ROUND_HALF_UP to paise. Discounts apply to additional work. Duplicate IDs/feature keys in a quote are rejected. Multiple Extra revision items share one event fee; remaining included allowance blocks it. Defects, included work and uncertain classes are non-billable.

The UI invalidates quotes after relevant edits and compares input fingerprints before approval. It blocks replay, unresolved classes, unselected billable rows and charging removals. These are guest prototype controls, not a server-trusted commercial ledger. API callers can submit classifications/prices; no real payment occurs.

## Security and hosting

Keys remain in server environment variables and use a provider HTTP header. Raw provider errors/secrets are not returned. Rendering uses textContent/value. CSP, frame denial, no-sniff, no-referrer and API no-store headers are applied. Pasted prompts cannot invoke tools. AI limiting is per-process, not production-grade distributed protection. Render/Docker configuration is supplied; public deployment and container execution are not established by local tests.

## Glass interface upgrade

`preferences.js` runs synchronously in the head to apply saved theme/motion before CSS paints. `ui.js` manages the theme reveal (View Transitions where available), reduced-motion-aware pause, native help dialog, mobile menu and pointer light. These are separate from commercial data handling. Preferences use their own storage key and fail safely if storage is denied.

`index.html` provides an Overview and six workspace views. Real hash links (`#overview`, `#analysis`, `#clarify`, `#brief`, `#scope`, `#price`, `#history`) preserve native back/forward and modifier-click behaviour. The app intercepts only unmodified primary clicks. The sculptural SVG is explicitly decorative; no fabricated chart/measurement is displayed.

`rebuildReviewedGraph` in app.js applies the returned knowledge.dependencies/labels/impact rule pack after status/exclusion review and after change approval. It activates immediate decisions without confirming them, prunes untouched generated Missing items and updates questions/graph. Saved analyses from earlier versions lacking a rule pack remain readable and show a re-analysis notice. The basic deterministic ranking is still not advanced information gain or cumulative impact analysis.

The SVG renderer now uses directed levels with distinct node positions instead of the ring layout. A readable dependency-connection list supplements keyboard node selection. The UI shares dark/light CSS tokens for graph status colours and offers requirement filters, exact quotation amounts and actual version summaries.

Intent rules now distinguish no-problem/no-change/preserve-feature language from exclusions, flag modal/conditional requests as Unclear, and cover additional sign-in, card-payment, catalogue and appointment paraphrases. They remain curated rules rather than a general semantic model. The 32 acceptance scenarios are developer-authored and used during development; they are not an independent held-out accuracy benchmark.

## Editorial design revision

The header now groups the app into three product modules; contextual Request/Decisions/Brief steps retain the existing hash routes. History/help/settings are in the footer. `editorial.css` owns the current palette/type/component overrides. Preferences include obsidian, mineral and archive colour directions, dark/light theme and a footer reduced-motion setting. The former header animation button is removed. Palette events are scoped to buttons, never the HTML root.

Newsreader and Instrument Sans WOFF2 files and original OFL licences are served from static/fonts with preload/font-display swap. No runtime font service is contacted.

The graph retains deterministic positions but uses curved SVG paths, initial node/edge reveal and selected-connection flow. Selection updates a source/status inspector, with clear/Escape and Review in brief. Camera and layout interactions remain separate from requirement data. A contained scrollable canvas avoids tiny mobile labels; a text connection alternative remains. Normal motion and OS reduced motion are both supported.

Short visible question labels map to complete accessible/copied questions. Acceptance criteria, method details and priority rationale are progressive disclosures; original source, backend classifications, quote formulas and approval logic are retained.
