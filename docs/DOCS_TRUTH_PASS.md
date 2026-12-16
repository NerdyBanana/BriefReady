# Documentation truth pass - 16 December 2026

All 17 audited stale claim groups are resolved below. Repeated statements in a group are covered together. Historical evidence is retained under the dated banner "Historical: superseded by 0.5.0, see README"; old counts and implementation gaps are not asserted as current facts. No application, test, ranking, chain, drift, pricing or evaluation-case file is changed.

| # | Audited location before edits | Resolution |
| --- | --- | --- |
| 1 | README.md:81, rules unchanged | Corrected: former held-out informed one later policy fix; before/after numbers and taint stated. |
| 2 | README.md:61, every test ledger | Current ledger is 258 cases; old 154/130 evidence is explicitly historical. |
| 3 | ARCHITECTURE.md:59 and repeated basic-ranking denial | Current clarification and deterministic fallback distinguished; earlier absence claims explicitly scoped to historical Round 2. |
| 4 | ARCHITECTURE.md:67, no hash chain | Current replay-bound chain described separately from the historical absence statement. |
| 5 | EVALUATION_UPGRADE.md:1, 0.4.1 candidate | Original dated source retained beneath the historical banner, linked to current README. |
| 6 | EVALUATION_UPGRADE.md:33, three future improvements | Historical banner and current handoff identify all three as implemented. |
| 7 | TEST_CASE_RESULTS.md:3, 154 current cases | Current 258-case ledger and source-linked results precede the preserved historical ledger. |
| 8 | Handoff source:18 and repeated unimplemented commitments | Historical source banner plus FINAL_HANDOFF.md describes all three implemented workflows and limits. |
| 9 | Handoff source:54, no baseline integrity | Current handoff describes local hash protection and explicitly excludes authentication/legal proof. |
| 10 | Handoff source:65 and repeated no-import statement | Current handoff describes verified preview, confirmation, refusal and legacy opt-in; old text archived. |
| 11 | Handoff source:120, future highlighting | Current handoff records code-point offsets and implemented UTF-16-safe highlighting; old text archived. |
| 12 | Handoff source:213, proposed stable identity | Current handoff records implemented UUID identities; old proposal archived. |
| 13 | Handoff source:250, open integrity choices | Current handoff states chosen local guest storage, canonical chain, legacy boundary and external checkpoint; old choices archived. |
| 14 | Handoff source:244, decide whether to publish 0.4.1 | Current candidate is 0.5.0; current CI/live/publication status remains TO BE CONFIRMED. |
| 15 | Handoff source:261, improve/evaluation baseline | Old branch/commit/test snapshot archived; current local main/version and latest ledger are linked. |
| 16 | ROUND3_PLAN.md:5, earlier branch/version snapshot | Current plan summary is 0.5.0; original snapshot retained beneath a dated historical section. |
| 17 | ROUND3_PLAN.md final frozen-rules assertion | Current evaluation paragraph discloses the later availability fix and unclean former holdout; Task 4 text archived. |

## Facts that remain open

The Task 7 user-fact fields contain placeholders, not completed facts. Team names/actual contributions, roadmap items/owners/dates, label review details, outside tester details, CI result and live URL check are visibly **TO BE CONFIRMED**. No supplied option such as green, red or not run is treated as selected. Prior automated observations are not converted into current user confirmation.

The supplied AI disclosure is recorded: Claude (Anthropic) for prompt-writing/review in planning/auditing; Codex for implementation/tests/documentation; Gemini for optional runtime extraction. Historical planned team roles are not completed contributions.

## Scope and verification

This pass changes documentation and a generated handoff PDF only. The full suite is rerun with BRIEFREADY_E2E=1; actual results are recorded in TEST_REPORT.md. No remote CI, live URL probe, push, merge or deployment is performed. File hashes and Git changed-path checks confirm application and tests are unchanged.

Final documentation-only full suite: **258/258 passed**, no failures/errors/skips, same case names as the release run; pytest 364.20s. JUnit: BriefReady_MVP/test-results/docs-truth-final.xml. One existing dependency warning remains. All 17 groups are resolved; the current complete ledger is generated from that actual run. PDF: four pages, existing Word/Poppler tooling, rendered/visually checked with unsupported inherited author metadata omitted. All human/CI/live fields remain unconfirmed.
