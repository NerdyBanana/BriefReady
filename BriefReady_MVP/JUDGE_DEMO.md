16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# BriefReady - two-minute demonstration

For the implemented local Round 3 features use [ROUND3_DEMO.md](ROUND3_DEMO.md). The published-release walkthrough below is a historical Round 2 flow; local work has not changed public hosting.

Lead with the problem: "A client calls a new feature a small revision. BriefReady helps a freelancer show what was agreed, what changed, and the proposed price, with evidence."

Public guest app: https://briefready-mvp.onrender.com. Public source: https://github.com/NerdyBanana/BriefReady. Free hosting: first load may take about 60 seconds. Open it before a scheduled demonstration. Use only synthetic or anonymised data.

## Main walkthrough - works in the published release

| Approximate time | Show | Explain |
| --- | --- | --- |
| 0:00-0:25 | Start a project brief, load sample, analyse. Optionally enable Gemini with synthetic text. | Confirmed, Unclear and Missing items have separate evidence. The actual processing method is visible. |
| 0:25-0:45 | Open Decisions, select a graph node, inspect its source. | Missing decisions are questions, not automatically approved features. Interpretation choices are simulations. |
| 0:45-1:05 | Open Brief, inspect exclusions and unresolved items, record a demonstration baseline at INR 30,000. | Human review creates the agreement; an unresolved decision stays pending. This is a local demo approval. |
| 1:05-1:35 | Compare the sample change. Review auth, cart and payments as Scope expansion; colour as Included revision. Select the three extras and calculate. | INR 5,000 + 4,000 + 7,000 on top of 30,000 produces INR 46,000. With a 10% discount on extras, INR 44,400. Unmentioned features need review; absence alone does not prove exclusion. |
| 1:35-2:00 | Record demo approval, inspect history, reload, export. | A proposed quote changes the recorded agreement only after explicit approval. Old snapshots and source evidence remain available. |

If Gemini quota is exhausted, explain the visible fallback and continue the rules workflow. Do not describe a fallback response as successful AI inference. Demonstrate the defect case below if asked about commercial safety.

## Questions worth being ready for

- **Why a graph?** It exposes immediate decisions, such as payment provider and fulfilment, that a short message leaves unresolved. It is a domain decision graph, not a claim of complete dependency reasoning.
- **Why not just use a chatbot?** The product preserves source evidence and review state across the brief, approved baseline, change review and deterministic quotation. Pricing is not invented by the model.
- **Does the client really approve here?** It records the user's account of approval in browser storage. Authenticated client sign-off is not implemented.
- **How accurate is it?** Regression tests verify specified behaviours. There is no independent general-language accuracy/F1 benchmark; classifications require review.
- **What changed from Round 1?** Vanilla JS/SVG and browser storage replace the proposed React/database setup to fit the free-hosted guest MVP. Advanced research and integrity capabilities remain Round 3 work.

## Optional local candidate challenges - not yet published

Use http://127.0.0.1:8011 for these new 0.4.1 checks. Do not claim they are in the public app until publication and live verification.

1. Analyse "Do not add payment gateway." Payment remains excluded, with no positive addition proposed.
2. Approve "Build a five-page website with a contact form." Compare "Add three more pages. The contact form is not sending emails." See `5 -> 8, +3 pages` as expansion and the form repair as a nonbillable defect. Set the total fee for the additional pages manually; no per-page fee is assumed.
3. Approve "Export monthly sales reports as CSV." Compare "Download monthly sales reports as CSV." Review the wording candidate. The key stays unmatched until you click Use this baseline match; classification still needs review afterward.

## Round 3 commitments

All three are now implemented locally on `codex/round3-commitments`: expert-assumption clarification, temporal integrity with external-head verification, and cumulative scope drift with source-backed paths. See ROUND3_PLAN.md, ROUND3_DEMO.md and ROUND3_VALIDATION.md for exact behaviour, demonstration and limitations. No public release is claimed for this branch.

Significant AI assistance was used in code, design, testing and documentation. Describe actual human contributions only after the team confirms them. No form has been filled or submitted by this walkthrough.
