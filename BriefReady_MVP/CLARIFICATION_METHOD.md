# Clarification planning v1

Current 0.5.0 note (16 December 2026): the former held-out set informed one later availability fix and is no longer clean. The off-model retained availability prompt uses deterministic fallback. Current diagnostic held-out counts are 46 / 23 / 8 before -> 48 / 22 / 9 after; see ../evaluation/RESULTS.md. The eight-project table and no-tuning wording below are historical before-fix evidence, not current full-package counts.

16 December 2026 - **Historical: superseded by 0.5.0, see README** (../README.md). Original dated claims below are retained as historical evidence, not current version, feature, test-count, CI or live-release status.


The browser supports catalogue and booking models. Priors in `static/clarification.js` are **expert-set assumptions**, versioned commerce-expert-v1 and booking-expert-v1. They are not model confidence, historical frequencies, measured accuracy or calibrated probabilities. The commerce model distinguishes browse, enquiry, gateway/manual checkout and delivery/pickup. Booking distinguishes enquiry, calendar/platform and owner/team availability. Other / undecided is an unmodelled outcome with no fabricated probability.

For each applicable question, deterministic answer partitions define `IG = H(states) - sum P(answer) H(states | answer)` in bits. Assumed answer distributions are sums of scenario weights; conditional weights renormalise after explicit planning review. The UI exposes the distributions, entropy and remaining expected entropy. The old 0–100 impact value remains a separate heuristic. Conflicts have a critical ordering override; explicit Ask this next and Defer remain available without dropping questions. Unknown domains, unsupported question partitions, invalid priors and incompatible decisions use labelled deterministic fallback. The user can choose the deterministic checklist directly.

Recording a scenario choice creates answer evidence and leaves the requirement Unclear. A separate **Review scenario decision** action affects question planning and Missing prompts only. Brief status review and commercial agreement remain separate. Existing explicit status/exclusion review of online ordering also retains its domain meaning. Branch changes remove only irrelevant untouched generated rows; source/answer/edited records remain inspectable. Historical answers on inactive branches do not constrain the new conditional distribution. New free-text answers reopen a planning decision. Re-analysis resets the working planner, while temporal history retains earlier records.

The active graph omits inactive branch nodes/edges even when their answer records are retained in the brief/history. Independently observed source features are preserved: explicit online payments still raise provider/refund decisions without requiring an inferred online-ordering agreement. A recorded unreviewed answer appears as Unclear in the working graph; neither graph status nor a scenario prior creates a scope approval.

## Reproducible validation and limits

Tests independently calculate a known entropy partition and cover conditional changes, invalid priors, conflicts, undecided, overrides, fallback, reload and evidence preservation. Eight developer-authored synthetic projects in `tests/fixtures/round3_clarification_projects.json` declare applicable domain-critical decisions. The evaluation asks each planner's next domain question until its domain queue closes, using the same fixture answers. Business questions outside these two domain models remain in the app and are excluded from both counts.

The Round 2 reference is `tests/fixtures/round2_rebuild_reference.js`: the `rebuildReviewedGraph` function copied verbatim from commit `1e122b8`, wrapped only to supply isolated state. It uses the unchanged domain dependency pack. Simulated manual review confirms an answered row and explicitly excludes online ordering for browse/enquiry or online payments for manual payment. This records the status/exclusion choices a reviewer would make; it does not evaluate free-text answer interpretation. The advanced planner uses explicit scenario planning review. Neither simulation approves a commercial agreement.

| Synthetic project | Adaptive | Frozen Round 2 | Exhaustive domain pool |
| --- | ---: | ---: | ---: |
| Clothes / browse | 1 | 1 | 6 |
| Cafe / enquiry | 1 | 1 | 6 |
| Books / gateway + delivery | 6 | 6 | 6 |
| Crafts / manual payment + pickup | 4 | 4 | 6 |
| Salon / enquiry-only booking | 1 | 3 | 3 |
| Clinic / owner calendar | 3 | 3 | 3 |
| Studio / team platform | 3 | 3 | 3 |
| Classes / team calendar | 3 | 3 | 3 |
| Total | **22** | **24** | **36** |

Both algorithms cover all **22 declared critical decisions**, with zero missed decisions on these fixtures. The adaptive queue has zero irrelevant domain questions; the frozen Round 2 queue has two (availability/cancellation for enquiry-only booking). The generated detail is `test-results/clarification-evaluation.json`. The exhaustive pool is an additional simple reference, not the Round 2 count.

These are deterministic code/fixture measurements, not an independent user study, real-world savings or general accuracy. Fixtures were used during development, are not held out, and share a small curated domain model. Manual answer-to-status/exclusion mapping is controlled by the fixture. No empirical calibration score is claimed: independently labelled outcomes are still needed to assess the expert assumptions. Improvements on these fixtures do not establish broad superiority or measured dispute reduction.


## Task 4 broader evaluation

The earlier eight-project comparison above is retained as historical development evidence. The reproducible offline package in [evaluation/RESULTS.md](../evaluation/RESULTS.md) now evaluates 32 AI-annotated synthetic projects with a frozen 16/16 split, full-question/miss/error counts and matched critical-coverage prefixes. Descriptive probability scores are limited to forecasts actually used. It reports equal/worse cases, including an enquiry-availability miss, without product tuning or a general accuracy claim.
