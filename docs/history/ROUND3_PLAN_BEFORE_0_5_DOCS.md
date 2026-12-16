16 December 2026 - **Historical: superseded by 0.5.0, see README** (../../README.md). Original dated claims below are retained as historical evidence, not current version, feature, test-count, CI or live-release status.

# Round 3 commitments — implemented locally

16 December 2026 update: the branch is merged into local **main** and version **0.5.0** is prepared, without push or deployment. [Release checklist](../RELEASE_CHECKLIST.md) and [validation](../../BriefReady_MVP/RELEASE_VALIDATION.md) supersede the earlier local 0.4.1 delivery snapshot below. Enquiry availability now requires its own answer review; [evaluation](../../evaluation/RESULTS.md) retains original labels/results and reports the informed before/after rerun without claiming clean holdout status.

14 December 2026. Branch `codex/round3-commitments`, based on the tested 0.4.1 evaluation candidate. This is an unreleased local build; FastAPI version metadata remains 0.4.1. No public deployment, runtime dependency, account, database or hosting configuration was changed. The handoff's earlier open decisions are resolved by the user's implementation instructions.

| Commitment | Delivered workflow | Contract / evidence |
| --- | --- | --- |
| Probabilistic clarification | Catalogue/booking scenarios, labelled expert priors, entropy/information gain, separate answer/planning review, conditional questions, undecided, overrides, deferral and deterministic fallback | [Method](../../BriefReady_MVP/CLARIFICATION_METHOD.md), eight synthetic project fixtures, browser tests |
| Temporal evidence integrity | Stable IDs, typed state/review/approval/supersession links, canonical SHA-256 chain bound to workspace state, external-head checkpoints, read-only file verification, exact recovery export | [Format/trust model](../../BriefReady_MVP/INTEGRITY_FORMAT.md), hashlib vectors and adversarial tests |
| Cumulative drift and downstream impact | Original-to-approved and approved-to-pending views, unique IDs, reversals/re-additions, page totals, transition history and source-backed cycle-safe paths | [Counting/path method](../../BriefReady_MVP/SCOPE_DRIFT_METHOD.md), multi-version/browser and ambiguity tests |

An answer, drift count or impact path cannot approve work, select a charge or change an agreed price. Evidence, answers and reviews stay separate. Decimal pricing is unchanged; uncertain identity/classification stays Unclear. Hashing provides no client authentication or legal admissibility. Source highlighting converts Unicode code-point offsets.

Use [ROUND3_DEMO.md](../../BriefReady_MVP/ROUND3_DEMO.md) for the repeatable demonstration, TEST_REPORT.md / ROUND3_VALIDATION.md for dated results, and DECISION_LOG.md for implementation decisions. The original commitments and validation goals below are retained for traceability.

Still weak: independent prior calibration/user outcomes, broader domain/semantic coverage, guest durability and production abuse protection. No accounts, cross-device storage, payments or comprehensive accessibility/load certification were added. The synthetic evaluation compares the frozen Round 2 rebuild function with controlled manual answer review; it is not a user study or general accuracy claim. Local tests do not establish deployment/CI/container execution of this branch; public hosting was left untouched.

## 1. Advanced probabilistic clarification optimisation

Replace fixed-priority ordering with explicit alternative states, conditional decisions and defensible answer probabilities. Use information gain only with stated probability sources; retain an undecided path, human override and deterministic fallback. Recompute relevant branches after reviewed answers.

User benefit: ask useful next questions and avoid irrelevant follow-ups while retaining critical decision coverage.

Validation: project-separated labelled cases; compare questions asked at equal critical coverage with the Round 2 checklist; record calibration where probabilities are used. Report actual results rather than treating proposed targets as achievements.

## 2. Temporal Requirement Evidence Graph with SHA-256 integrity verification

Add typed/versioned requirements, source and answer evidence, approvals and supersession links. Canonicalise append-only events with schema version, previous hash and SHA-256 digest. Verify the chain and report altered/missing/reordered records, with appropriate privacy/redaction behaviour.

User benefit: inspect requirement lineage, supporting evidence and decisions, with detectable accidental/local tampering.

Validation: stable canonicalisation vectors, lineage reconstruction and deliberate event alteration/deletion/reordering. A fully rewritten and rehashed local chain is not independently authenticated. Do not promise legal admissibility or tamper-proof storage.

## 3. Cumulative scope drift and downstream dependency impact

Compute original-to-current approved and current-to-pending deltas using stable requirement identities. Deduplicate additions/removals/modifications; traverse active downstream paths with cycle protection and explain potential effects. Keep developer-reviewed effort and commercial decisions separate from graph counts.

User benefit: see how small changes accumulate and which approved features may be affected before agreeing to further work.

Validation: multi-version projects with reversals, re-additions, paraphrases, pending conflicts and cycles. Verify unique counts, reproducible paths, original/latest comparisons and no duplicate commercial application. Effort percentages require reviewed positive original estimates.


Verified workspace import is now available in History with preview, backup, explicit replacement and read-only refusal for broken/unknown chains. See [the integrity contract](../../BriefReady_MVP/INTEGRITY_FORMAT.md) and [import validation](../../BriefReady_MVP/WORKSPACE_IMPORT_VALIDATION.md). This is local integrity work; no public deployment was changed.


Task 4 adds the [frozen offline evaluation package](../../evaluation/RESULTS.md): 32 synthetic AI-labelled projects, separate 16/16 development/held-out results, one-command runner and split-isolation test. This closes the missing evaluation-package artefacts; it does not establish independent calibration or broad NLP accuracy. Product ranking, priors, rules and UI remain frozen.
