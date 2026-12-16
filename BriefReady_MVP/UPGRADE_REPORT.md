16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Current MVP assessment and upgrade history

Local 0.4.1 follow-up: 12 selected exploratory failures are corrected, explicit custom matching still requires review, page-count changes retain agreed totals across versions, clarification is more focused, and 154 checks pass. This strengthens the MVP's functional evidence; it does not establish a winning probability or general AI accuracy. The hosted release and its assessment below are unchanged until publication is approved. See EVALUATION_UPGRADE.md for the concrete scope and limits.

Version 0.4.0, 10 December 2026. The current editorial interface and public deployment supersede the historical glass-interface and deployment-hold notes below.

## Current hosted MVP self-assessment

**80/100, or 8/10 for a Round 2 MVP.** This is a subjective internal assessment, not independent validation or a prediction of judge scores. Production readiness is materially lower, approximately 6/10.

| Area | Available | Awarded | Evidence and limits |
| --- | --- | --- | --- |
| Core workflow and pricing | 30 | 27 | Reviewed brief, source evidence, baseline, comparison, exact fixed/hourly/revision quotes, approval/rejection and reload work. Sign-off remains a local record. |
| Requirement intelligence | 25 | 16 | Real hosted Gemini works and grounded/negation regressions pass. General semantic matching is still shallow; 32 curated scenarios are not an independent accuracy benchmark. |
| Interface and usability | 25 | 22 | Distinctive editorial palettes, local fonts, interactive graph, disclosure-based copy and responsive guest flow. Full accessibility and independent usability are unverified. |
| Reliability and operation | 20 | 15 | All 130 tests, Docker checks and live guest/Gemini probes pass. Free-host cold starts, browser-only persistence and basic rate limiting constrain real-world operation. |
| **Total** | **100** | **80** | **A working Round 2 demo; insufficient evidence for 9/10.** |

The biggest improvement would be independently testing diverse briefs and change requests, then fixing measured extraction/matching errors. Trusted shared persistence and approval, broader accessibility/touch testing, and measured operational behaviour are further work. Advanced Round 3 clarification, evidence integrity and cumulative drift remain unimplemented. The existing first-load note is live in the app and README.

## Historical predeployment upgrade

## Implemented plan

1. **Intent safety:** fixed no-problems/no-issues/no-changes and preserve-feature negation; conditional/modal wishes remain Unclear. Added a small set of account/sign-in, card-payment, product-browsing and appointment paraphrases. Original quotes and review controls remain authoritative.
2. **Useful graph:** reviewed status/exclusion changes activate immediate dependencies and prune untouched generated Missing decisions. Approval refreshes the current draft graph without rewriting old snapshots. Dependent features stay unconfirmed. Directed levels replace overlapping circular positions, and a readable connection list complements the visual.
3. **Requested interface:** deep violet glass, lavender/pink/mint accents, complementary ivory/plum light theme, floating pill navigation and a decorative sculptural SVG. Separate hash routes cover Overview, intake, graph, brief, scope, price and evidence. No fabricated predictions, scores or testimonials were added.
4. **Working controls:** native history/modifier links, persisted theme applied before first paint, circular reveal where View Transitions is supported, fallback colour change, visible motion pause, reduced-motion handling, a compact mobile menu, native keyboard dialog, skip link, evidence disclosures and requirement filters. Theme colours apply to graphs as well as controls.
5. **Evidence:** regression tests, 32 inspectable curated scenarios, desktop/light/mobile captures, live Gemini probe and the INR 46000 sample path. Final-run metadata is recorded in TEST_REPORT.md and TEST_CASE_RESULTS.md.

No new frontend/graphics dependency was needed. The SVG sculpture is decorative, not a data visualization. Requested font families have readable system fallbacks; no external font service is required.

## Validation scope

The final full run passed 128/128 cases (101 backend/configuration/scenario and 27 real-browser cases), with zero failures, errors or skips, after the typography, graph and fold-animation fixes. The standalone smoke also passed. The mobile tests caught transient horizontal overflow during the perspective fold; the direction and origin were corrected without weakening assertions. Native new-tab verification uses a browser-context page event because a modifier-click tab need not have an opener/popup relationship.

The 32 scenario cases all passed their specified expected-key/status/exclusion and Missing-decision checks. They are developer-authored acceptance scenarios used during development, not independent or blind held-out model evaluation. They do not establish general NLP accuracy, macro-F1 or a user-intent probability.

A fresh synthetic Gemini probe succeeded: Gemini + rules, status success, 3 accepted provider rows, source-evidence check true and explicit payment exclusion retained. Seven inspected captures cover Overview dark/light/mobile, intake, graph and proposed pricing dark/light. The captured quote is INR 46000 and the capture run reported no JavaScript page errors and no mobile overflow. Runtime secrets remain server-side.

## Local-MVP self-assessment

| Area | Available | Awarded | Reason |
| --- | --- | --- | --- |
| Workflow and commercial correctness | 30 | 27 | Complete reviewed guest path; exact fixed/hourly/revision quotes; explicit approval/rejection and retained snapshots. Guest/local commercial controls have limits. |
| Requirement intelligence and evidence | 25 | 16 | Known safety failure fixed, conditional wishes conservative, common paraphrases and reviewed branching checked. General semantic matching, NLI and independent accuracy evaluation remain incomplete. |
| Interface and usability | 25 | 23 | Visual brief implemented, both themes, route/history/dialog/motion/mobile/filter checks and inspected captures. Independent usability and full accessibility remain unverified. |
| Reliability and verification | 20 | 16 | Extensive actual regressions and live/provider checks. No independent production/load evaluation or successful container/public-host verification. |
| **Total** | **100** | **82** | **About 8/10 for the local Round 2 MVP, not a judge prediction or production-readiness score.** |

This is an explicit internal assessment against the rubric established before implementation. It is not independent approval. Cosmetic quality alone did not determine the score.

## What would justify 9/10

- Blind/independently reviewed real-world or permissioned anonymised briefs and change cases, with reported classification errors, synonym/negation coverage and source-support quality.
- Broader reviewed semantic matching and domain detail handling without overclaiming confirmation.
- Several independent users completing the guest path, with observed usability issues fixed; screen-reader, touch-device and comprehensive contrast checks.
- Deployment verification: public repository, anonymous hosted walkthrough, container startup and real free-host latency/recovery. These checks are not complete and publishing was not performed.

## Preserved for Round 3

Advanced probabilistic information-gain clarification, SHA-256 temporal evidence integrity, and cumulative drift/advanced downstream impact remain future capabilities. Basic branch updates and local version history are foundations only.

## Inspect locally

Open http://127.0.0.1:8010/?v=0.4#overview. Start a project brief, then load the sample. Theme and motion controls are in the floating header; Quick guide also appears in the footer. Use synthetic approvals only for the sample.

Read PREDEPLOYMENT_PLAN.md, TEST_REPORT.md, TEST_CASE_RESULTS.md and FEATURE_AUDIT.md. Source ZIP: workspace outputs/BriefReady_Round2_MVP_Source.zip. UI captures: workspace outputs/ui-*.png. Curated scenario data: tests/fixtures/intent_scenarios.json; observed results: workspace outputs/intent-evaluation.json.
