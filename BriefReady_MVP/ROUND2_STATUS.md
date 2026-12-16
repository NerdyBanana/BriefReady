16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Round 2 status

10 December 2026: published 0.4.0 guest MVP is verified at https://briefready-mvp.onrender.com, with public source and hosted Gemini. Local 0.4.1 on `improve/evaluation` has 154 passing tests and further scope/clarification fixes; it is not yet published. Preview: http://127.0.0.1:8011. See EVALUATION_UPGRADE.md. Earlier audit states below are retained as history.

## Implemented

- Guest workspace, synthetic sample, guided flow and responsive interface.
- Optional live Gemini structured extraction, processing consent, strict validation, exact source checks and visible failure fallback.
- Confirmed/Unclear/Missing requirements, exclusions, contradictory-polarity handling, concise quotes, retained clause evidence and exact offsets.
- NetworkX domain decisions and draggable/zoomable/filterable/keyboard-operable SVG graph.
- Catalogue/booking interpretation simulations and an Other/undecided choice; no simulation silently approves requirements.
- Fixed-impact question ordering, recorded answer evidence, manual review, basic conditional dependency updates and heuristic completeness.
- Editable brief, acceptance criteria, deliverables checklist, copying and manual requirements.
- Original reviewed baseline, source preservation, revision/hourly terms and approval notes.
- ScopeGuard canonical/alias matches, side-by-side evidence, operation labels, explanations and editable classifications/review reasons.
- Conservative unmentioned-feature handling, removal review and non-billable defects.
- ScopePrice catalogue/fixed/hourly charges, revision allowance, one extra fee per event, discounts and itemised proposed quotation.
- Duplicate lines, stale quotes and repeat approval safeguards; explicit approval, successor versions and rejected-request records.
- Reload persistence, stale-tab warning, separate guest-context isolation, storage-error handling and JSON export.
- Backend/Chromium tests, Render config, Dockerfile and GitHub Actions workflow.

## Known limits / changes from Round 1

1. Vanilla frontend/local SVG replaces React, TypeScript, Tailwind and React Flow. Browser localStorage replaces the planned relational database.
2. No accounts, collaboration, cross-device sync, JSON import, authenticated sign-off or immutable server audit. One workspace per browser origin. Export before clearing; private browsing may discard data when closed.
3. Matching uses curated canonical keys/aliases, not embeddings, NLI or AnyJev. No measured classification accuracy/F1 or probabilistic calibration. Unknown synonyms and complex negation may be missed. Exact source checks are not complete semantic support verification.
4. Domain coverage is a small starter set. Free-form responsibilities, complex dates, page details and custom workflows often require manual review/entry.
5. Questions use fixed priorities/immediate dependencies. Reviewed status/exclusion changes now activate and prune immediate generated dependencies; natural-language answers still require manual review. Completeness is an unweighted item ratio; interpretation choices are simulations.
6. Operations are heuristic; split/merge requests and downstream effects need manual review. Comparison uses latest approved scope; original snapshots are in history, but no complete original-to-current delta report exists.
7. Guest commercial controls are not a trusted server ledger. INR-only; no automatic credits, taxes, payments, invoices, bundle pricing or market estimates. Users review rates/hours/classifications. One approved request counts as one revision event.
8. AI depends on network/key/model/quota. Successful local synthetic tests do not prove a future Render environment is configured.
9. Public deployment/cold starts and Docker execution are not verified. The local Docker engine was stopped. No independent usability study, p95 benchmark, penetration test or exhaustive accessibility audit is claimed.

Advanced clarification optimisation, temporal hash-chain integrity and cumulative drift remain reserved in ROUND3_PLAN.md. See TEST_REPORT.md and CONTRIBUTIONS.md for evidence and disclosure.

## Checklist audit result

A fresh full run passed 90/90 cases (69 backend/configuration and 21 Chromium) with no skips. A separate repaired smoke walkthrough and live Gemini probe passed. The local preview was restarted to apply audit fixes. See FEATURE_AUDIT.md for the complete 24-area verdict and TEST_CASE_RESULTS.md for every expected/actual case. This result does not close the semantic-matching, automatic answer-driven graph-recomputation, broader extraction, mobile/accessibility or public-deployment gaps described above.

## Version 0.4 interface / intelligence upgrade

Implemented the supplied violet-glass direction with dark/light themes, persisted preferences, reduced-motion-aware controls, an SVG sculpture, native hash routes/history, compact mobile navigation and a keyboard-operable help dialog. Existing guest and commercial flows are retained. Added requirement filters, directed graph layout, readable dependency connections and actual history summaries.

The earlier no-problems-with-login failure is corrected; conditional wishes remain Unclear and common domain paraphrases are recognised. Reviewed decisions update immediate graph branches without approving dependent features. Broad semantic matching is still partial; the original neural-model/accuracy ambitions are not claimed complete. Reserved Round 3 capabilities remain unimplemented. Deployment remains on hold at the user's request.

Current validation and assessment are in UPGRADE_REPORT.md, TEST_REPORT.md and TEST_CASE_RESULTS.md; the earlier 90-case audit is historical evidence.

## Current editorial revision

The newer visual direction supersedes purple glass: black/gold by default, with petrol/copper and oxblood/parchment alternatives and light themes. Three-module header; contextual brief steps; local Newsreader/Instrument Sans; less repeated copy; disclosure-based details; curved, animated, selectable dependency map with source inspector. No backend extraction/pricing feature was removed or changed in this UI revision. See DESIGN_REVISION.md and the refreshed test report/ledger for final verification.

## Public deployment - 10 December 2026

The user authorized deployment. Guest app: https://briefready-mvp.onrender.com. Public repository: https://github.com/NerdyBanana/BriefReady. The free Singapore service passed the hosted sample through quote, approval and reload, all 32 curated API scenarios, pricing guards, assets, mobile graph and guest-context isolation. All 130 tests also passed on GitHub's Python 3.11 Linux runner; Docker build/run/health passed after a startup-probe retry correction. Prior deployment-hold and Docker-unverified notes above are historical. Hosted Gemini is now configured with explicit user authorization; both real API inference and the browser consent flow succeeded. The app and README display the free-host first-load note. See DEPLOYMENT.md for evidence and free-host cold-start limits.
