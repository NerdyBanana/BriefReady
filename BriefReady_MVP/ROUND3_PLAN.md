# Three Round 3 improvements

Future commitments from the supplied brief; not fully implemented in Round 2.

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
