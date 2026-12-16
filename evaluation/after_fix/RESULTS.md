# Clarification evaluation results

## Before fix / after fix

**The held-out set informed this fix, so it is no longer a clean test.** No original case or label was edited. Regression projects live outside both splits. After-fix results are diagnostic reruns, not independent validation.

| Split | Arm | Before questions / missed / errors | After questions / missed / errors |
| --- | --- | --- | --- |
| development | old | 59 / 12 / 2 | 59 / 12 / 2 |
| development | new | 57 / 12 / 0 | 58 / 12 / 1 |
| held_out | old | 50 / 22 / 10 | 50 / 22 / 10 |
| held_out | new | 46 / 23 / 8 | 48 / 22 / 9 |

Original before-fix raw data: results.json (unchanged SHA-256 recorded in execution_record.json). Current source fingerprints: policy_revision.json, an explicit override of only the enquiry policy and release metadata; manifest.json and all case hashes remain frozen.

The following tables describe the **after-fix** run. Extra questions and errors relative to the original labels are reported without relabelling. The original product and first evaluation were frozen at 7697b8d; this authorised policy change supersedes that product freeze for the listed files only.

### Tradeoffs against before fix

The retained question fixes the named-slot miss, but also adds availability questions where the original labels did not require them. These extra labelled errors remain visible. Equal/worse categories later in this report compare with the old checklist, not with the before-fix planner.

| Changed project | Before new Q / missed / errors | After new Q / missed / errors |
| --- | --- | --- |
| salon-enquiry | 1 / 0 / 0 | 2 / 0 / 1 |
| hold-lawyer-enquiry | 1 / 0 / 0 | 2 / 0 / 1 |
| hold-clinic-slot-enquiries | 2 / 1 / 0 | 3 / 0 / 0 |

## Known limitation — unresolved enquiry availability

**Task 6 update (16 December 2026): fixed by explicit user instruction.** Enquiry now retains availability until its own recorded answer is reviewed as resolved or irrelevant. This is a policy fix informed by the held-out result, so the reused held-out set is **no longer a clean test**. Original labels and results stay unchanged; after-fix reruns are diagnostic only. The historical diagnosis and do-not-tune instruction below explain the earlier Task 5 boundary; the user's Task 6 authorisation supersedes that boundary for this one fix. No priors or ranking formula were tuned.

Diagnosis: **bug relative to the case's reference annotations**, not an answer that resolved the decision. `hold-clinic-slot-enquiries` requires named slots and explicitly leaves availability ownership undecided. The new trace asks booking_type=enquiry and a generic custom question, but never asks availability; the fixture's availability=owner answer is therefore never recorded/reviewed. The old trace asks it. A generic custom-scope question is not credited as resolving the specific availability decision under the published method. Labels remain synthetic and not independently human-reviewed.

The booking model's `availability.when.booking_type=[calendar, platform]` makes availability irrelevant for enquiry; `Clarifier.sync()` deletes its question and untouched generated row. Proposed fix, **not applied**: retain availability until a separate reviewed answer resolves ownership or establishes that it is irrelevant, rather than inferring this from enquiry-only booking.

**The held-out set must not be used to tune rules, priors or ranking.** Preserve the reported regression and validate any future policy change using fresh independently labelled cases. No product code changed for this diagnosis.


Product frozen at commit 7697b8d before new case authoring; SHA-256 source/case fingerprints are in manifest.json. The enquiry availability policy was subsequently fixed with knowledge of held-out results; priors and ranking formulas remain unchanged.

## Method and labels

32 distinct synthetic projects, 16 development / 16 held-out. Codex (AI assistant) authored the annotations; no independent human review. Eight development projects extend the previously seen fixtures. Originally, held-out projects were authored after product freeze; their results later informed this explicit policy fix. This is procedural holdout, not independent blind validation: the author knew the product and domains overlap. Each JSON records message, answers, critical/acceptable/already-stated decisions and label provenance/rationale.

Both arms use the same in-process rules-only build_analysis input (use_ai=False). The old arm uses the verbatim Round 2 rebuild function from 1e122b8; the new arm uses the production planner with the documented enquiry-retention fix and current reviewed-graph rebuild. A fixture reviewer supplies answers/status/exclusion choices. No free-text answer understanding is scored. No approvals or prices are generated. Chromium runs offline with requests blocked; no HTTP server/provider is used.

Ask each unattempted question at most once, until its queue has no new questions (80-step safety limit). Undecided answers remain unresolved and are not asked repeatedly; asking a critical decision counts as coverage, not agreement. Critical missed = labelled required decision never asked. Clarification errors count duplicate mapped questions, questions already answered in the intake, or questions outside critical/acceptable labels (one error per question). Custom/manual keys map conservatively to custom_scope only; generic questions receive no credit for unstated specific custom decisions. These error counts are question-applicability labels, not NLP accuracy.

## Queue completion results

| Split | Cases | Critical labels | Old questions | New questions | Old missed | New missed | Old errors | New errors |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| development | 16 | 69 | 59 | 58 | 12 | 12 | 2 | 1 |
| held_out | 16 | 57 | 50 | 48 | 22 | 22 | 10 | 9 |

## Comparable critical-decision coverage

Queue totals above include all cases and must be read alongside misses/errors. To compare ranking at equal complete coverage, the following uses only nonempty-critical cases where both algorithms asked every required decision. It counts each queue prefix through the last critical decision; it excludes cases with zero critical decisions or any miss. The excluded cases remain in the main table, so reduced coverage is never presented as a question saving.

| Split | Matched complete cases | Old prefix questions | New prefix questions |
| --- | ---: | ---: | ---: |
| development | 12 | 53 | 53 |
| held_out | 9 | 32 | 32 |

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
- Product hashes are checked on every run. The explicitly authorised policy fix invalidates clean held-out status; further tuning needs fresh independent cases. Raw traces are in results.json.

## Reproduce

From the repository root: `.\.venv2\Scripts\python.exe evaluation\run_eval.py` (Windows), or `python evaluation/run_eval.py` in an environment with the pinned app/development dependencies and installed Playwright Chromium. No installation or network is performed by the command. `--split development` avoids held-out execution; `--output-dir PATH` isolates generated reports.
