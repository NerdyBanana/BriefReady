# Round 3 decision log

## 2026-12-16 — prepare 0.5.0 locally on main

Fast-forward local main to the Round 3 branch; no conflicts. Confirm 1e122b8 and previous published 1fdb6bf are ancestors. Bump only FastAPI version metadata to 0.5.0, with a short changelog and an explicit policy-revision fingerprint for app.py; preserve the original evaluation manifest/raw results. Render YAML, Dockerfile and CI paths still match files/pins and remain unchanged. Docker engine is unavailable locally, so only static/container-contract checks are claimed.

Add a standard-library rules-only status CLI that accepts an origin, checks health/OpenAPI 0.5.0/synthetic analysis, reports PASS/FAIL without response bodies, and never requests AI. The earlier final-phase JSON had no tracked reusable script; this makes its collection step reproducible. Test failures and local service integration without production requests. Add a redacted worktree/all-reachable-history pattern scan and a deleted-history fixture. Keep private .env ignored. Document non-force main push and a history-preserving restore/commit/push rollback to 1fdb6bf for the owner; do not execute them. Full results are recorded in RELEASE_VALIDATION.md.

Before acceptance, reproduce a Linux checkout mismatch between the Windows raw result checksum and Git's LF blob. Accept LF/CRLF JSON formatting conversion only; retain the original checksum/data and reject altered content in a dedicated test. Stop the incomplete full run and restart it after this evaluation-plumbing correction. No ranking, model, prior or scoring changes are involved.

0.5.0 final full suite with `BRIEFREADY_E2E=1`: **258 passed, 0 failures, 0 errors, 0 skipped** (pytest 336.59s; JUnit 336.393s), including all **242 baseline cases and 16 new cases**. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/release-final.xml`. Pre-commit non-shallow worktree/all-reachable-history pattern scan: clean, .env ignored/untracked; repeat after the commit. Local status command passes; no production request, remote CI, Docker build/run, push or deploy. Both required ancestors remain confirmed and no merge conflicts occurred.

## 2026-12-16 — Task 6 enquiry availability policy fix

The user explicitly authorised the previously proposed fix. Enquiry alone cannot resolve availability ownership. In Clarifier.sync only, retain availability until a recorded answer is separately reviewed as Confirmed (including an explicit exclusion for irrelevance) or through the existing answer-linked planning review. A status change without recorded answer evidence does not suffice. Leave the model's conditional distributions, prior weights, ranking formula and all other branch gates unchanged. The retained off-model prompt uses the existing deterministic fallback rather than the enquiry model's assumed not-applicable probability. Preserve recorded history and all commercial invariants.

Add three new regression projects outside both frozen splits, with a UI test each, plus a confirmation-without-answer negative test. The earlier eight-project test now explicitly expects the extra unresolved availability prompt on salon-enquiry instead of asserting it away; fixture labels are unchanged. Original 32 cases, manifest and first raw results remain immutable. Explicit sidecar source fingerprints authorise only this policy and later release metadata changes; the runner refuses other changes and cannot overwrite original results.

Diagnostic held-out new-arm counts: **46 / 23 / 8 before → 48 / 22 / 9 after** (questions / missed decisions / labelled errors). Development: **57 / 12 / 0 → 58 / 12 / 1**. The named-slot miss is fixed, but salon/lawyer enquiry labels count the retained question as extra. The held-out set informed the fix and is no longer a clean test. No further tuning or relabelling follows this inspection. Focused policy checks: five passed, including all three new regression cases and the existing eight-project comparison. Baseline before Task 6 is the unchanged 011c4ad full run: 242 passed; the release will receive a new full run.

## 2026-12-16 — Task 5 diagnosis and visible gaps

The held-out clinic enquiry regression is an unresolved availability decision pruned by the booking-type gate, relative to AI-authored reference labels. Document the proposed retain-until-resolved fix, but do not apply it or tune on held-out cases. The evaluation report renderer preserves this Known limitation on rerun; no evaluation scores, cases, priors or product rules change.

Keep the existing app/drift/chain/pricing sources intact. Add separate DOM presentation adapters for the three comparison tabs and a timing-only API notice; no guest schema or persisted UI fields are introduced. Net counts aggregate the existing original-to-latest diff, while event counts sum existing approved transition deltas, including reversals. Rejected and pending proposals stay outside approved totals. Text/icons and border patterns distinguish states independently of colour. Keep source/rule basis and unresolved/stale labels.

Use ARIA tabs with roving focus and wrapping arrows/Home/End, focus rings, 44px targets and all-six-theme graph/text contrast checks under reduced motion. Wrap first health/workspace completion with a five-second polite delay notice, preserving original API semantics. Exact synthetic demo steps and per-improvement limits are in docs/DEMO_SCRIPT.md. Baseline: 231 passed; final verification is recorded in VISIBLE_GAPS_VALIDATION.md. No push, merge or deployment.

Task 5 final full suite with `BRIEFREADY_E2E=1`: **242 passed, 0 failures, 0 errors, 0 skipped** (pytest 472.63s, JUnit 472.360s), including all **231 baseline cases and 11 new cases**. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/visible-final.xml`. Frozen source/case hashes and the first held-out raw result remain unchanged. Scripted Chromium checks cover exercised keyboard, touch, contrast, reduced-motion and delay states; they are not accessibility certification. The availability policy bug remains documented and unfixed by design.

## 2026-12-14 — stable identities and preserved sources

Browser-local guest storage, expert-assumption priors with deterministic fallback, and an externally retained chain head are user decisions. No infrastructure or commercial engine change is needed.

`rid` is a workspace UUID for a logical requirement; `key` remains a domain/matching key and `id` a display label. The registry reuses identities for the same reviewed key, including removal/re-addition. Different custom keys are not semantically merged. Explicit custom match review reuses the chosen key's identity while classification stays Unclear. Legacy snapshots are linked only by existing exact keys; this does not retrospectively authenticate them.

Source messages have separate immutable IDs and exact text. Answers receive separate IDs. Highlighting converts code-point offsets using Array.from and validates the exact quotation before displaying a mark. Neither identities nor highlights approve work or calculate money.

Baseline before changes: `BRIEFREADY_E2E=1`, 154 passed (139.92s); one existing Starlette/HTTPX deprecation warning.

## 2026-12-14 — temporal evidence and external checkpoint

Use a synchronous browser SHA-256 implementation so an event and workspace persist atomically in one localStorage write. Independent hashlib vectors check it. Canonical event values exclude fractional numbers; workspace decimals are preserved inside exact JSON-string patches. Full retained state is replay-bound to the chain, rather than merely hashing an unrelated event list. The versioned contract is in INTEGRITY_FORMAT.md.

Keep the external checkpoint out of persisted guest state; copy/download it and paste it for a later check. A retained ancestor verifies its prefix, with later extension explicitly labelled. No checkpoint means full rewriting and consistent suffix truncation remain undetectable. Old snapshots migrate as one unverified legacy import. Integrity failures block edits; export and read-only file verification remain available. Failed persistence rolls back baseline/approval/rejection transitions. No client identity, trusted timestamp or legal proof is claimed.

## 2026-12-14 — expert-assumption clarification planning

Use small explicit catalogue/booking scenario models and deterministic answer partitions. Expected information gain is displayed in bits, separate from the existing 0–100 heuristic. Priors are assumptions; unsupported/invalid models fall back. Keep Other / undecided, manual ordering and deferral. A scenario answer and its separate planning review are distinct events; neither confirms scope. Inactive branch answers remain history and stop constraining the active model. Existing manual feature status/exclusion review continues to activate domain decisions.

Eight distinct synthetic projects cover declared domain-critical decisions. Compare against an exhaustive domain pool with transparent counting, not a fabricated Round 2 interaction benchmark or accuracy claim. See CLARIFICATION_METHOD.md. Independent outcomes/calibration remain weak and explicitly unmeasured.

## 2026-12-14 — cumulative drift and downstream paths

Use stable identities for separate original-to-latest-approved and latest-to-pending views. Show net counts separately from per-version transitions. Repeated/conflicting identities stay Unclear and are blocked from commercial approval. Unresolved states do not imply removal. Explicit page quantities support cumulative totals without price inference; edited wording drops stale quantities.

Snapshot the domain pack with approved versions. Traverse sorted active edges with BFS/visited protection, stopping at excluded or unconfirmed intermediate features. Removed roots use former dependencies. Every path displays source/review provenance and rule basis. Counts are structural and wording-based; no effort or price estimate is derived. See SCOPE_DRIFT_METHOD.md for exact counting and limitations.

## 2026-12-14 — explicit temporal graph edges

Make lineage independently inspectable with typed source-support, answer-inform, review, approval, requirement-state and supersession links inside new event payloads. Preserve hashes of earlier version-1 events without links. Test both ancestor checkpoint extensions and exact first-broken-event reporting, plus approved requirement/version supersession. An optional typed edge does not authenticate the actor or retrospectively verify legacy history.

## 2026-12-14 — restoration and recovery hardening

Validate nested Round 3 sources, identities, planner state, spans, saved rule packs and match candidates before using restored data. Retain the exact unreadable/corrupt localStorage value for recovery export instead of exporting an empty substitute. Malformed temporal fields remain readable as verification failures without breaking the screen. Bound page-number parsing and cumulative structural totals to avoid oversized-integer crashes or unsupported metadata. Verify mobile/keyboard/reduced-motion flows; these checks are not a comprehensive accessibility certification.

## 2026-12-14 — active graph versus archived branch evidence

Visual review found retained child answers could remain connected after their scenario branch became inactive. Keep those records in the brief/temporal history, remove their inactive graph nodes/edges, and retain independent observed-source requirements/questions. In particular, explicit online payments must still raise provider/refund decisions even before catalogue ordering is settled. Added assertions for both sides of this boundary; restart the full regression suite after the correction.

## 2026-12-14 — failed migration must not claim persistence

A negative quota test reproduced a startup warning that claimed migration succeeded even when its save failed. Report the migration as temporary, preserve the exact original retained value and keep export available. The prior complete run passed 210 cases; rerun the expanded full suite after this correction and final reference-evaluation additions.

## 2026-12-14 — frozen Round 2 clarification comparison

Add a test-only verbatim copy of the original rebuild function from commit 1e122b8. On the same eight synthetic projects, simulate explicit manual status/exclusion review and compare full domain-queue completion: advanced 22 questions, Round 2 24, exhaustive pool 36. Both cover all 22 declared critical decisions; Round 2 retains two irrelevant enquiry-booking prompts. Publish the controlled mapping/stopping method and development-data limitations; these counts are not a general accuracy or user-study claim.


## 2026-12-14 — final acceptance evidence

After the final changes: **211 passed, 0 failures, 0 errors, 0 skipped** (128 backend/configuration/scenario and 83 Chromium cases; JUnit elapsed 237.489s). All **154 original cases** remain present and passing; **57 new cases** were added. Code/tests verified at `bb4765e`; the following delivery commit updates documentation only. JUnit: `test-results/round3-final.xml`. The complete named case ledger is [ROUND3_TEST_CASES.csv](ROUND3_TEST_CASES.csv).

The eight synthetic reference projects reproduce 22 adaptive versus 24 frozen-Round-2 questions (36 exhaustive), with all 22 declared critical decisions covered by both implementations. Keep independent calibration, broader domain validation and browser trust limits explicit. Local preview runs on 127.0.0.1:8011; no public deployment, new infrastructure or credential change was performed.

## Task 3 — verified JSON import within integrity

Verify the untouched file before replacement; use an import-only strict field/type boundary and reject malformed, extra, duplicate/unsafe or non-finite fields, including historic patches. Preserve modern event bytes/heads; never call save(), pricing or approval handlers while replacing. Preview, backup offer, Cancel and explicit confirmation precede one atomic storage write. Check stale state both before and after confirmation. Broken/unknown chains stay read-only.

Use the existing migration functions only for the known unversioned pre-chain format, with explicit legacy opt-in and an unverified-history label; do not treat unknown numbered schemas as migratable. Saved prices/approvals are restored, never newly decided. Add fixed optional-field canonical vectors plus import/adversarial/round-trip tests and evaluation/README.md without expanding the clarification feature. Full results are recorded in WORKSPACE_IMPORT_VALIDATION.md. Do not push, merge or deploy.


Task 3 acceptance: Final full suite: **230 passed, 0 failures, 0 errors, 0 skipped** (JUnit 318.174s), including all **211 baseline cases and 19 new import/vector cases**. One existing Starlette/HTTPX deprecation warning remains. JUnit: `test-results/import-final.xml`. All prior cases are present and passing; no existing assertions were removed. Fixed optional-field SHA-256 vectors are recorded in INTEGRITY_FORMAT.md. Baseline 1e122b8 remains intact, API metadata is 0.4.1, and evaluation/README.md now exists. No push, merge or deployment.

## Task 4 — frozen clarification evaluation only

Freeze app.py, app.js, clarification.js and the Round 2 reference at 7697b8d before authoring the new cases. Manifest records normalised source/case hashes and disjoint project splits. Use 32 AI-labelled synthetic projects (16 development / 16 held-out), including the original eight as development. Run development before the first held-out execution; never tune product rules, priors, ranking or UI against held-out results. No production file changed and no blocking product bug was fixed.

Offline runner uses in-process rules-only extraction and local JavaScript in offline Chromium, with the provider disabled and browser requests blocked. It measures full-queue counts, misses and labelled question errors, plus matched full-critical-coverage prefixes. Probability scoring applies only to modelled distributions actually used; no probability is invented for the heuristic checklist. Fixture review is controlled, not free-text understanding or authenticated agreement.

First held-out outcome: old/new questions 50/46, missed critical decisions 22/23, errors 10/8. Four fewer questions include an additional missed availability decision; this is not a blanket improvement. Matched full-coverage prefixes are 30/30 on eight cases. Report 14 equal, one worse and one better held-out project; leave product behaviour unchanged. Synthetic AI labels and correlated small-sample probability scores do not establish general accuracy or calibration. Full validation is recorded with evaluation/RESULTS.md. Do not push, merge or deploy.


Task 4 full suite: **231 passed, 0 failures, 0 errors, 0 skipped** (JUnit 341.104s). All 230 baseline cases remain present and passing, plus one subprocess evaluation/split-isolation test. Baseline before the task: 230 passed in 301.34s. One existing Starlette/HTTPX deprecation warning remains. Source/case freeze verified after the suite. The raw first held-out artefact is unchanged; no tuning or relabelling followed inspection. Package test details are in evaluation/VALIDATION.md.


## Judge journey — 0.5.1 (16 December 2026)

Make the supplied detailed Boutique Website text the landing example while retaining the original sample and price catalogue as a secondary choice. A separate DOM-only module owns exact example constants, seven-step guidance and its own progress key; no guide navigation saves or invokes business actions. The change loader stages DOM text, then explicitly requested business actions pass it through the existing input/save/stale-quote boundary. Engine files remain unchanged; app.py differs only in API version. The evaluation fingerprint override follows that metadata change without editing cases, original outcomes, priors or ranking.

Real rules-only execution is deliberately not tuned: 3 Confirmed / 5 Unclear / 7 Missing, scenario alternatives present; six tentative change rows include a generic Additional request and conservative design expansion suggestion. Document these weaknesses rather than removing rows or manufacturing approval. Demonstration classification/amount choices are explicit presenter decisions, not extraction results. Keep assumptions, synthetic evaluation/reused held-out limits, external checkpoint/trust limits, legacy uncertainty, curated matching, Docker and scripted-Chromium limits, and missing independent human validation.

Acceptance: 272/272 passed, zero failures/errors/skips (JUnit 690.04s; BRIEFREADY_E2E=1); all 258 baseline IDs retained plus 14 new UI cases. See JUDGE_JOURNEY_VALIDATION.md. No independent validation or CI result is inferred.


## 0.5.2 - text-only walkthrough and release-truth freeze

Add the exact requested manual ScopeGuard review hint and generic Additional request explanation without setting any classification, selection or workspace field. Preserve all analysis, ranking, priors, integrity, drift, commercial and stale-quote behavior. Add one browser check against real API suggestions and version-only release metadata checks. Use source/hosted separation: owner deploys manually in Render and reads current info.version at review time; this task never polls production. Missing team, roadmap, label review, tester and CI facts stay TO BE CONFIRMED; no independent human validation exists yet. Preserve the eight limits and diagnostic evaluation caveats. Archive the previous detailed test report rather than reusing old hosted snapshots as current truth.

Acceptance: 273/273 passed, zero failures/errors/skips (JUnit 597.38s) with BRIEFREADY_E2E=1; all 272 preceding cases retained plus one new exact-hint/no-auto-classification browser regression. CI not checked by this task. No production contact or deployment poll.
