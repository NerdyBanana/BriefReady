# Judge journey validation — 0.5.1

16 December 2026. 272/272 passed, zero failures/errors/skips (JUnit 690.04s; BRIEFREADY_E2E=1). Baseline 258/258; all prior test IDs retained. No source engine, ranking, prior, chain, drift or pricing logic changed. Original sample text and prices remain unchanged. API release metadata and the smoke check version are 0.5.1; the evaluation's explicit metadata hash override follows that version change only.

## Reachability and evidence

- Overview → Start guided example → Analysis: exact Boutique Website/request, Gemini OFF, no API call or workspace write from loading/navigation (`test_guided_cta_exact_unsaved_text_no_business_actions`).
- Show all steps / Take me there / Hide / Show walkthrough / Restart walkthrough: separate progress key, saved byte-for-byte workspace unchanged through reload (`test_walkthrough_reload_hide_restart_never_writes_workspace`).
- Original secondary sample and cancellation preserve the prior agreement and guide (`test_existing_sample_and_cancelled_guided_replacement_preserve_agreement`, `test_cancel_original_sample_keeps_current_walkthrough_and_workspace`).
- ScopeGuard → Load example change request: exact unsaved form text. Explicit subsequent calculation/approval uses the existing input boundary; stale quotation cannot be approved (`test_example_change_is_unsaved_and_cannot_approve_stale_quote`).
- Mobile 375×812, all six palette/theme combinations: visible focus, keyboard controls, 44px targets, no page overflow, ≥4.5:1 exercised text contrast, reduced motion (`test_guided_keyboard_mobile_targets_reduced_motion`). This is scripted Chromium only, not comprehensive accessibility certification.
- Blocked guide storage leaves actual workspace controls functional; empty scenario/version/pending screens explain next steps; prerequisites focus a real destination without errors (`test_guided_storage_failure_does_not_break_controls`, `test_empty_states_and_prerequisites_offer_real_next_steps`).
- Exact real rules-only messages, explicit user actions through V1.1, actual chain verification/copy, three drift tabs, export/reload persistence (`test_real_detailed_example_full_explicit_journey_and_observed_output`). Runtime observation artefact: ignored `test-results/judge-example-results.json`; this document retains its measured findings.

## Observed output, not desired output

Original: **3 Confirmed / 5 Unclear / 7 Missing**; scenario comparison **yes**. First questions: online purchase versus browse-only catalogue; agreed budget; exact launch date and review milestones. Test server has no Gemini key (not_configured), and browser request payloads explicitly use_ai=false. No remote provider call is inferred from a configured service.

Change request: Additional request = **Unclear**; authentication, cart, payments, design and pages = **Potential scope expansion**. Raw pending drift: **0 added / 0 removed / 0 modified / 0 exclusion changes / 6 unresolved**. Raw approved drift: all counts **0**. No automatic agreement or price change occurred.

The presenter explicitly classified the extra generic row as Clarification, Design as Included revision, and auth/cart/payment/pages as Scope expansion; explicitly selected amounts 5000/4000/7000/1500, calculated **47500**, and confirmed demonstration approval. These are synthetic manual choices, not extraction results or a measured accuracy score. Approved structural additions then equal **6**, including the generic clarification record. That acknowledgement row is a real extraction weakness needing careful review, not something this UI change removes. A selected generic expansion with no reviewed amount correctly blocks quotation; page pricing remains a fixed line amount rather than an automatic quantity multiplier.

## Limits and release truth

Unsaved example drafts can be lost before the first explicit analysis/save; guide progress persists separately. Loading a new example asks before replacing existing in-memory work but does not back it up automatically. Hide/restart do not clear saved project data. Progress tracks interactions, not semantic correctness, client approval or trustworthiness. No new free-hosting notice is added.

Priors remain labelled assumptions; heuristic scores are not probabilities. Evaluation is AI-labelled and the reused held-out set is no longer clean. Hashing does not establish client authentication, trusted time or legal admissibility; consistent truncation/rewrite needs an external checkpoint, and legacy history stays unverified. Dependency coverage is curated. Docker execution and green CI are unverified here. Human review, outside testers, contributions and an owned/dated roadmap remain TO BE CONFIRMED.

Deploy verification is a separate post-push OpenAPI watch. Until observed, prepared source version 0.5.1 is not proof of hosted version. Existing metadata-only smoke checker: `python tools/final_phase_status.py URL`.
