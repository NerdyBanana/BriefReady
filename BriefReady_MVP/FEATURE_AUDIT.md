16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Checklist audit: what is actually built

Local candidate update: 0.4.1 adds reviewed custom-wording suggestions, explicit page-count deltas, polarity/fault fixes, progressive questions and immediate source readability. All 154 local checks pass. These changes have not been published; the audit's hosted 0.4.0 evidence below remains separate. See EVALUATION_UPGRADE.md and TEST_REPORT.md.

Audit date: 10 December 2026. Scope: the user's pasted QA checklist and the supplied Round 2 development brief. The Round 1 PRD is a proposal, not a feature-completion claim.

**Verdict: the core hosted MVP works, but not every feature in the original proposal/development brief is fully implemented.** The current regression suite passes **130/130 cases (101 backend/configuration, 29 Chromium browser)** locally and on GitHub's Linux runner. Public guest, Gemini, mobile, quote/approval and Docker checks also passed. Passing those cases does not establish general model accuracy or comprehensive real-user usability.

## All 24 checklist areas

Statuses describe the scope in the actual-result column. Source names and exact regression names allow independent inspection. [TEST_CASE_RESULTS.md](TEST_CASE_RESULTS.md) records every collected test's expected and actual result.

| # | Capability / required expectation | Status | Actual result and evidence |
| --- | --- | --- | --- |
| 1 | Guest startup; health 200; configuration distinct from inference | Implemented and verified | `app.py`, `static/index.html`; `test_health`, `test_page`. No login. Health does not claim successful inference merely because a key exists. |
| 2 | Usable synthetic sample / independent walkthrough | Implemented and verified | `static/app.js`; `test_complete_sample_copy_approval_and_reload`; repaired standalone `tests/browser_smoke.py` passed against the running preview. |
| 3 | Extract explicit, vague and missing requirements without invented confirmations | Partially implemented | `app.py`; supported patterns/grounding tests pass. Known vague design/deadline terms are handled. General-language extraction and complex ambiguity are not comprehensively solved or accuracy-benchmarked. |
| 4 | Exact quotations/offsets; original text separate from edits/answers | Implemented and verified | `app.py`, `static/app.js`; `test_source_spans_are_exact_unicode_substrings`, `test_answers_editable_brief_and_source_preservation`, `test_missing_decision_displays_recorded_answer_evidence`. Traceability is verified, not general entailment. |
| 5 | Explicit negative requirements stay excluded | Implemented and verified for tested cases | `app.py`; `test_coordinated_exclusions` (five cases), `test_ai_cannot_reverse_exclusion`. Curated negation is not a general linguistic proof. |
| 6 | Contradictions remain Unclear and visible; cannot be approved as opposite confirmed facts | Implemented and verified | `app.py`, `static/graph.js`, `static/app.js`; `test_conflict_is_unresolved_and_high_priority`, `test_design_preserves_requested_colour_and_conflicts_stay_unclear`, `test_conflicting_confirmed_polarities_cannot_be_baselined`. |
| 7 | Graph integrity, drag, pan, zoom/reset, filters and keyboard selection | Implemented and verified | `static/graph.js`, `app.py`; `test_graph_integrity`, `test_graph_drag_zoom_filter_and_keyboard`. Audit added direct pan assertions. No advanced downstream impact engine is claimed. |
| 8 | Interpretation simulation / undecided; no implicit approvals | Implemented and verified for catalogue/booking options | `static/app.js`, `app.py`; `test_interpretations_do_not_override_exclusions`, browser graph/simulation test. Audit explicitly verifies Other/undecided clears simulation without approval. Not a general interpretation model. |
| 9 | Clarification evidence, review, persistence and basic graph updates | Implemented and verified for the rule pack | `static/app.js` rebuilds immediate dependencies on reviewed status/exclusion changes and after approval. `test_reviewed_answers_activate_and_prune_dependencies` verifies activation, pruning, source preservation and reload. Advanced optimisation remains reserved. |
| 10 | Editable brief, acceptance criteria, copying and confirmed-only checklist | Implemented and verified for the MVP fields | `static/app.js`; `test_hourly_quote_and_acceptance_criteria`, answer/source tests. Acceptance criteria remain user-entered; rich automatic objective/owner/acceptance extraction from the proposal is incomplete. |
| 11 | Explicitly reviewed baseline preserving original source/terms | Implemented and verified | `static/app.js`; complete-workflow tests preserve V1.0 and original request. Conflicting confirmed polarities are now blocked. Unresolved items can remain pending after explicit review. Approval is a local user record, not authenticated client sign-off. |
| 12 | ScopeGuard matching, explanations, comparison, manual corrections | Partially implemented | `app.py`, `static/app.js`; scope/regression/removal tests pass. Canonical keys and curated aliases are implemented. General semantic/embedding matching and complex split/merge changes are not. |
| 13 | Included-feature defect does not automatically charge | Implemented and verified | `app.py`; `test_scope`, `test_defects_and_included_revision_allowance`, parameterised non-billable tests. |
| 14 | Removal review; no automatic price/scope mutation | Implemented and verified for supported features | `app.py`, `static/app.js`; `test_removal_is_separate_from_addition_and_stays_nonbillable`, `test_removal_approval_and_rejected_request_history`. No automatic credit calculation. |
| 15 | Fixed sample INR 46,000; discounted sample INR 44,400 | Implemented and verified | `app.py`; `test_prices`, `test_complete_sample_copy_approval_and_reload`, `test_required_sample_discount_total`. |
| 16 | Hourly/fixed combination INR 36,975; reject invalid rates/hours | Implemented and verified | `app.py`, `static/app.js`; `test_hourly_and_fixed_quote_exact_money`, `test_hourly_work_cannot_be_unpriced_or_overflow`, hourly browser test. |
| 17 | Included revision allowance; one event fee across several items | Implemented and verified | `app.py`, `static/app.js`; backend and browser event-fee tests; remaining included allowance blocks extra fees. |
| 18 | Duplicate-line rejection, stale quote invalidation, no repeat approval | Implemented and verified within the guest workflow | `app.py`, `static/app.js`; duplicate-charge, stale-quote and repeated-approval assertions pass. Not a trusted multi-user server ledger. |
| 19 | Explicit approval appends version; rejection preserves agreed state | Implemented and verified | `static/app.js`; complete-workflow/removal/rejection tests. `test_clarification_preserves_acceptance_criteria` verifies criteria are not erased by a clarification. |
| 20 | Reload, isolated contexts, stale tabs and corrupt/denied storage | Implemented and verified for tested cases | `static/app.js`; original storage tests plus `test_structurally_corrupt_storage_shows_recovery` (graph/evidence/quote). Damaged data is not silently overwritten. |
| 21 | Actual Gemini response; visible fallback; local-only mode | Implemented and verified locally and on Render | `app.py`; synthetic public API and browser-consent probes succeeded with Gemini + rules, three accepted provider rows, valid source quotes and preserved exclusion. HTTP/schema/timeout/rate-limit mocks and malformed-parts cases pass. Local-only provider-call prevention passes. |
| 22 | Text-safe rendering, prompt-like inputs, limits and private-file protection | Implemented and verified for listed regression cases | `app.py`, `static/app.js`; XSS/input/header/file-isolation/provider-secret tests and `test_prompt_like_input_cannot_create_approval_or_billing`. Not a full penetration test or production security certification. |
| 23 | Responsive workspace layouts and usable controls | Partially verified | `static/style.css`; every workspace checked for horizontal overflow at 375px; desktop interactions and screenshots checked. Prior live capture checked 390px. Full touch-device/screen-reader/accessibility coverage is not established. |
| 24 | Hosting compatibility / anonymous public deployment / Docker | Implemented and verified for the hosted MVP | Public app https://briefready-mvp.onrender.com and repository https://github.com/NerdyBanana/BriefReady were verified anonymously. All 130 Linux CI tests and Docker build/run/health passed. Hosted API, mobile, Gemini and complete quote/approval/reload probes passed. Free-host cold starts and long-term operation remain limitations. |

## Exact fixes made in this audit

- Malformed provider parts (null, string and object instead of part records) previously raised AttributeError. They now return `invalid_response` and a working rules fallback. The new tests reproduced three crashes before the fix.
- A proposed price could exceed the maximum supported by the next baseline/quotation. The API now rejects that proposal instead of producing an unusable approved-price state; the new test failed before the fix.
- Recorded answers for originally Missing decisions were stored but omitted from the evidence disclosure. They now appear distinctly, including after reload, without fabricating an original source quote.
- Two opposite requirements could both be manually marked Confirmed and baselined. The UI now requires resolving the conflicting inclusion/exclusion first.
- Applying an approved clarification could erase an existing acceptance criterion. Successor records now retain the criterion unless the feature is removed or a replacement criterion is supplied.
- Valid JSON with damaged nested graph/evidence/quote data could break startup. Restore validation now shows the recovery message and retains damaged data for explicit recovery.
- Commercial-term bounds now match the API's supported revision/rate ranges.
- The standalone smoke script used an obsolete `.edge` selector, wrong default preview port and a Windows-incompatible success message. It was repaired and passed independently.
- Added direct panning, undecided-simulation, required discount and prompt-like-input assertions. No failing assertions were weakened and no new skips were introduced.

## What remains to change

1. **Semantic matching:** broader paraphrases need a lightweight validated matcher or a clearly reviewed candidate-matching workflow. Current canonical/alias handling must not be marketed as general semantic understanding.
2. **Answer understanding:** basic reviewed graph updates are now implemented. Automatic semantic interpretation of arbitrary answers and advanced probabilistic branching remain future work.
3. **Extraction depth:** improve custom-domain coverage, responsibilities, precise dates and semantic support; evaluate against labelled held-out examples before claiming accuracy.
4. **Operations:** public deployment, anonymous walkthrough and container verification are complete. Measured cold-start recovery, sustained load, usage controls and long-term production monitoring remain future validation.
5. **Additional verification:** mobile touch interactions, accessibility, real-user usability and measured production performance remain unverified. No unsupported metrics are claimed.

Authenticated accounts, shared storage, JSON import, credits/taxes/invoicing and independently authenticated approvals are not built; they are outside the current guest MVP adaptation. The original React/database architecture was deliberately simplified, as documented in ARCHITECTURE.md and ROUND2_STATUS.md.

## Deliberately reserved for Round 3

- Advanced probabilistic clarification optimisation using information gain.
- Temporal Requirement Evidence Graph with SHA-256 hash-chained integrity verification.
- Cumulative scope drift and advanced downstream dependency impact analysis.

These remain substantial future work. Basic alias keys, a fixed-priority graph and local version snapshots are foundations, not completion of these commitments.

## Open and inspect

Local preview: http://127.0.0.1:8010. The project-owned process was restarted after the fixes. Use a fresh context for the synthetic walkthrough; existing valid browser data remains on the same origin.

Read [TEST_REPORT.md](TEST_REPORT.md) and [TEST_CASE_RESULTS.md](TEST_CASE_RESULTS.md). Generated test evidence is in `test-results/`; the refreshed source ZIP is in workspace `outputs/`.

## Upgrade after this audit

Version 0.4 adds the requested glass design, themes, motion controls, native routes, mobile navigation, filters, layered graph and readable connection alternative. The known no-problems-with-login negation failure is fixed. 32 developer-curated intent scenarios pass; this is not independent model-accuracy evidence. See UPGRADE_REPORT.md for the current local-MVP assessment and remaining path to 9/10. Public deployment remains unverified and intentionally on hold.
