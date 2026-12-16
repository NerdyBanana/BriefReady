# Clarification evaluation results

## Known limitation — unresolved enquiry availability

Diagnosis: **bug relative to the case's reference annotations**, not an answer that resolved the decision. `hold-clinic-slot-enquiries` requires named slots and explicitly leaves availability ownership undecided. The new trace asks booking_type=enquiry and a generic custom question, but never asks availability; the fixture's availability=owner answer is therefore never recorded/reviewed. The old trace asks it. A generic custom-scope question is not credited as resolving the specific availability decision under the published method. Labels remain synthetic and not independently human-reviewed.

The booking model's `availability.when.booking_type=[calendar, platform]` makes availability irrelevant for enquiry; `Clarifier.sync()` deletes its question and untouched generated row. Proposed fix, **not applied**: retain availability until a separate reviewed answer resolves ownership or establishes that it is irrelevant, rather than inferring this from enquiry-only booking.

**The held-out set must not be used to tune rules, priors or ranking.** Preserve the reported regression and validate any future policy change using fresh independently labelled cases. No product code changed for this diagnosis.


Product frozen at commit 7697b8d before new case authoring; SHA-256 source/case fingerprints are in manifest.json. No product rules, priors, ranking or UI changed for this task. No held-out results were used to tune them.

## Method and labels

32 distinct synthetic projects, 16 development / 16 held-out. Codex (AI assistant) authored the annotations; no independent human review. Eight development projects extend the previously seen fixtures. New held-out projects were authored after product freeze and never used to tune product logic. This is procedural holdout, not independent blind validation: the author knew the product and domains overlap. Each JSON records message, answers, critical/acceptable/already-stated decisions and label provenance/rationale.

Both arms use the same in-process rules-only build_analysis input (use_ai=False). The old arm uses the verbatim Round 2 rebuild function from 1e122b8; the new arm uses the unchanged production planner and current reviewed-graph rebuild. A fixture reviewer supplies answers/status/exclusion choices. No free-text answer understanding is scored. No approvals or prices are generated. Chromium runs offline with requests blocked; no HTTP server/provider is used.

Ask each unattempted question at most once, until its queue has no new questions (80-step safety limit). Undecided answers remain unresolved and are not asked repeatedly; asking a critical decision counts as coverage, not agreement. Critical missed = labelled required decision never asked. Clarification errors count duplicate mapped questions, questions already answered in the intake, or questions outside critical/acceptable labels (one error per question). Custom/manual keys map conservatively to custom_scope only; generic questions receive no credit for unstated specific custom decisions. These error counts are question-applicability labels, not NLP accuracy.

## Queue completion results

| Split | Cases | Critical labels | Old questions | New questions | Old missed | New missed | Old errors | New errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| development | 16 | 69 | 59 | 57 | 12 | 12 | 2 | 0 |
| held_out | 16 | 57 | 50 | 46 | 22 | 23 | 10 | 8 |

## Comparable critical-decision coverage

Queue totals above include all cases and must be read alongside misses/errors. To compare ranking at equal complete coverage, the following uses only nonempty-critical cases where both algorithms asked every required decision. It counts each queue prefix through the last critical decision; it excludes cases with zero critical decisions or any miss. The excluded cases remain in the main table, so reduced coverage is never presented as a question saving.

| Split | Matched complete cases | Old prefix questions | New prefix questions |
| --- | ---: | ---: | ---: |
| development | 12 | 53 | 53 |
| held_out | 8 | 30 | 30 |

## Equal or worse cases

Equal = identical question/miss/error counts. Worse = any new count exceeds the old count, even when another metric improves; this includes tradeoffs. Better requires no count worse and at least one lower. Counts do not measure usability or answer burden.

| Project | Split | Old Q / missed / errors | New Q / missed / errors | Why equal or worse |
| --- | --- | --- | --- | --- |
| clothes-browse | development | 2 / 0 / 0 | 2 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| cafe-enquiry | development | 2 / 0 / 0 | 2 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| books-gateway-delivery | development | 7 / 0 / 0 | 7 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| crafts-manual-pickup | development | 5 / 0 / 0 | 5 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| clinic-calendar-owner | development | 3 / 0 / 0 | 3 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| studio-platform-team | development | 3 / 0 / 0 | 3 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| classes-calendar-team | development | 3 / 0 / 0 | 3 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-plumber-website | development | 6 / 0 / 0 | 6 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-vague-business | development | 6 / 0 / 0 | 6 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-electronics-commerce | development | 5 / 0 / 0 | 5 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-furniture-shop | development | 10 / 0 / 0 | 10 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-audio | development | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-reports | development | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-stock | development | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| dev-languages | development | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-museum-catalogue | held_out | 2 / 0 / 0 | 2 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-farm-enquiries | held_out | 2 / 0 / 0 | 2 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-bakery-checkout | held_out | 7 / 0 / 0 | 7 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-spares-commerce | held_out | 5 / 0 / 0 | 5 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-sports-calendar | held_out | 3 / 0 / 0 | 3 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-coaching-platform | held_out | 3 / 0 / 0 | 3 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-clinic-slot-enquiries | held_out | 4 / 0 / 0 | 2 / 1 / 0 | Tradeoff/regression: inspect misses availability and per-question errors in results.json; fewer questions alone is not success. |
| hold-detailed-accountant | held_out | 8 / 0 / 8 | 8 / 0 / 8 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-no-project-stated | held_out | 1 / 5 / 0 | 1 / 5 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-conflicting-membership | held_out | 7 / 0 / 0 | 7 / 0 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-vague-startup | held_out | 1 / 5 / 0 | 1 / 5 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-podcasts | held_out | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-renewals | held_out | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-library | held_out | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |
| hold-community | held_out | 1 / 3 / 0 | 1 / 3 / 0 | Equal totals: same applicable queue or shared rule/generic-clarification limits. |

## Probability scoring (new arm only)

Score only actual information-gain answer distributions with a modelled fixture answer. Heuristic priorities are never probabilities. Undecided/unmodelled answers and deterministic fallback are unscored. Multiclass Brier is a proper probability score, not proof of calibration. ECE uses five equal-width bins of top-label confidence; both are descriptive on a tiny, synthetic, correlated sample. Old checklist has no probabilities and no calibration score.

| Split | Forecasts scored | Brier | Top-label ECE (5 bins) |
| --- | ---: | ---: | ---: |
| development | 18 | 0.647171 | 0.238492 |
| held_out | 14 | 0.618834 | 0.130612 |

## What these numbers do not show

- No general accuracy, real client question savings, dispute reduction, production latency or independent probability calibration is established.
- Synthetic AI labels may be wrong and were authored with product knowledge. Unique projects do not remove shared-domain/template similarity. No team member is claimed to have reviewed them.
- The controlled reviewer supplies structured choices and confirmations. Misses combine extraction/domain coverage and planner branching limits; they do not isolate ranking causally.
- A question being asked does not mean it was answered, understood, approved or priced. Generic custom prompts are deliberately not credited as resolving every specific need.
- Per-question calibration observations within one project are correlated; small bins and selected outcomes cannot validate expert priors for a real population.
- Product hashes are checked on every run. Correcting evaluation plumbing does not permit case relabelling or product tuning after held-out inspection. Raw traces are in results.json.

## Reproduce

From the repository root: `.\.venv2\Scripts\python.exe evaluation\run_eval.py` (Windows), or `python evaluation/run_eval.py` in an environment with the pinned app/development dependencies and installed Playwright Chromium. No installation or network is performed by the command. `--split development` avoids held-out execution; `--output-dir PATH` isolates generated reports.
