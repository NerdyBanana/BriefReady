# Cumulative scope and dependency impact

History compares V1.0 with the latest recorded approval. ScopeGuard compares that latest approval with a **read-only projection** of classified pending requests. The latter is labelled outside the agreement. Rejected proposals never enter either approved snapshot. Editing the incoming text marks the pending view stale until comparison runs again.

`static/drift.js` uses stable requirement UUIDs, not text similarity, graph size or counts of requests. Duplicate identical rows count once. Contradictory rows, missing identities, different identities claiming one domain key, tentative classifications and repeated pending identities stay Unclear. No automatic custom paraphrase match is added. Explicit match review retains the existing classification-review boundary.

Net additions/removals compare active Confirmed/non-excluded records. Modified means changed reviewed wording, title, acceptance criteria or explicit quantity; it does not assert a measured semantic/effort change. Unchanged unresolved records are not new drift. Moving an active requirement to Unclear is an unresolved transition, never an inferred removal. An item absent originally, added and later excluded has zero net active-scope addition/removal; its two recorded transitions remain visible. Re-addition reuses the identity. Current explicit exclusions and changed exclusion wording are visible separately. Exact reversals cancel; a reworded re-addition can still be a wording modification without becoming a second addition.

Explicit grounded page counts are structural metadata. Five pages, then eight, then ten shows one net modified requirement and 5 → 10 pages (+5); event history retains +3 and +2. Ambiguous counts are not guessed. Manual detail/answer edits discard stale structured quantities. No per-page rate is inferred. The existing Decimal price API owns every quotation.

## Paths and provenance

Approved versions snapshot the versioned domain rule pack used for impact. Older versions without one use the available saved analysis and are identified as a legacy basis. Breadth-first traversal sorts neighbours and uses a visited set, giving one reproducible shortest path per root/target. Only Confirmed, non-excluded features activate outgoing edges. Missing/Unclear decision targets can be shown as review prompts but do not activate further work. Explicitly excluded targets suppress edges. A removed root uses its former active dependencies so consequences of removing it remain inspectable.

Each displayed path shows its requirement UUID, observed quote or reviewed detail, source reference and the domain decision behind each hop. Multiple roots reaching a target yield one unique affected-target count while retaining their individual explanations. Cycles terminate. Missing rule packs are labelled unavailable rather than implying no impact. Paths can be expanded with keyboard/click interaction and never approve work, allocate effort or charge money.

## Tests and limits

Tests cover net reversals/re-additions, wording changes, repeated/ambiguous identities, unresolved states, stale and rejected proposals, duplicate pending requests, nonbillable defects, multi-version page totals, cycle/diamond graphs and excluded/unresolved intermediate nodes. The browser journey approves, removes and re-adds one deliverable, checks pending isolation, reload and unchanged prices for explicitly free changes. Commercial duplicate/replay and stale quotation checks remain active.

Domain rules are curated prompts, not measured causal impact or dependency completeness. The app does not estimate effort, duration, risk percentages or monetary impact from graph structure. Guest users record approval; there is no independently authenticated sign-off. Independent client projects and user feedback remain necessary before claiming general utility or accuracy.
