# BriefReady 0.5.2 - local test and release evidence

Source version: **0.5.2**. Live URL: https://briefready-mvp.onrender.com. Hosted deployment for this project is manual on its free-tier Render service. At review time open [/openapi.json](https://briefready-mvp.onrender.com/openapi.json) and read **info.version**; do not infer the hosted version from source, a push, or an earlier observation. This task does not contact or poll the live site. **CI not checked by this task; result TO BE CONFIRMED.**

Latest local full suite: **273/273 passed, zero failures/errors/skips (JUnit 597.38s)** with BRIEFREADY_E2E=1. The preceding unchanged 0.5.1 baseline passed **272/272**; that is historical local evidence, not CI or a hosted check.

## Change and proof

This release adds only ScopeGuard walkthrough/comparison text, release metadata and documentation. Analysis, ranking, priors, chain, drift and Decimal pricing logic remain unchanged. The walkthrough offers example review choices as plain text; it never assigns classifications or selects billable items. The generic-row note explains that an unrecognised wording row may stay Unclear and is never charged while Unclear. An unresolved classification still blocks final approval until separately resolved.

The new Playwright case `tests/test_judge_journey.py::test_scopeguard_hint_is_text_only_and_preserves_suggested_classifications` checks both exact hints, compares UI classifications with the real API response, and verifies unchanged selection, quotation, approved versions and chain through guide navigation and reload. Existing tests continue to cover commercial isolation, tampering/checkpoints, verified import/refusal/migration, Unicode spans, stale writes/quotes, drift reversals/reload, exact examples, keyboard/mobile/themes/reduced motion and offline evaluation. The release checker expects 0.5.2; its tests use fake responses and a local server, never production.

JUnit: `test-results/final2-full.xml`; focused validation: `test-results/final2-focused.xml`. These ignored local artefacts are regression evidence, not a user study, accuracy estimate or judge-score guarantee. No live checker or deployment poll is run in this task. The owner deploys manually in Render and checks info.version afterwards.

The [final handoff PDF](../docs/FINAL_HANDOFF.pdf) was regenerated with the existing installed Word exporter, rendered with existing Poppler tooling, visually checked on all four A4 pages, and checked for current version/test count/limits and omitted personal document properties. Repository links are portable. No new tooling was installed.

## Evidence limits and unfilled facts

- Expert priors are assumptions, not independent calibration; the 0-100 heuristic is not a probability.
- Evaluation is AI-labelled synthetic data; the former held-out set informed a later fix and is no longer clean. Original labels/results stay frozen; before/after diagnostic counts are in evaluation/RESULTS.md.
- Local hashes do not authenticate clients, provide trusted time or legal admissibility. Consistent truncation/rewrite needs an external checkpoint; an ancestor anchors only its prefix.
- Legacy history stays unverified; migration cannot authenticate the past.
- Dependencies and matching are curated and incomplete. Structural counts never infer effort or money; uncertain matches stay Unclear.
- Docker image build/run remains unverified locally. Static pin/path checks do not prove execution or green CI.
- Accessibility evidence is scripted Chromium only, not comprehensive WCAG, assistive-technology or cross-browser certification.
- Workspace durability is browser-local; there are no accounts, cross-device sync, independently authenticated sign-off or payment collection. Pending, rejected and hypothetical records stay outside approved totals; answers and views never approve work or change price.

Team contributions; roadmap items/owners/dates; label reviewer/cases/agreements/dates; outside tester count/roles/observations/use intent/dates; CI result: **TO BE CONFIRMED**. No independent human validation exists yet. Automated tests do not fill those fields. Existing Claude/Codex/Gemini assistance disclosure is retained in README.md and the handoff.

## Historical evidence

The preceding 0.5.1 run passed 272/272; the preceding 0.5.0 suite passed 258/258. Earlier 154/130-case figures are historical. Complete dated records and prior hosted observations are preserved in [the historical report](../docs/history/TEST_REPORT_BEFORE_0_5_2.md). None establishes today's hosted version. Current features/limits are in [README](../README.md), [handoff](../docs/FINAL_HANDOFF.md), [demo](../docs/DEMO_SCRIPT.md), and [release checklist](../docs/RELEASE_CHECKLIST.md).
