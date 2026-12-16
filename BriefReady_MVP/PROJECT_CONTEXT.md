16 December 2026 - **Historical: superseded by 0.5.0, see README**. Current summary: [README](../README.md). The original dated text is retained below and is not current feature, version, test-count, CI or live-release status.

# Project context

Updated 10 December 2026. BriefReady targets freelance web developers and small agencies facing ambiguous briefs, scope expansion disguised as revisions, and extra-work pricing disputes. Its modules are BriefReady, ScopeGuard and ScopePrice.

The supplied Detailed PRD is a Round 1 proposal, not evidence of implementation. The Round 2 form asks for a working public product, public repository, updated PDF, accurate feature/technical/limitation descriptions, and three substantial Round 3 commitments. The user's current instruction is to build the MVP first. No form has been filled or submitted.

The pasted development brief defines the desired build: grounded extraction, safe human review, complete guest workflow, deterministic prices, failure handling, Render preparation, actual tests and honest AI disclosure. Its three reserved capabilities are in ROUND3_PLAN.md.

## Implemented decisions

- Retain vanilla HTML/CSS/JavaScript and FastAPI; no architectural migration.
- Store guest workspaces, versions and decisions in browser localStorage, with no server project database or registration.
- Optional Gemini structured extraction, Pydantic validation, source checks and labelled rules fallback.
- Domain dependencies are decisions to clarify, not approved deliverables.
- Match changes using canonical keys and curated aliases; uncertain cases need review.
- Keep fixed/hourly/revision pricing independent of AI. Only explicit local user approval changes the recorded agreed scope/price.
- Preserve original/successor snapshots and rejected requests. One extra revision event has one fee, even if it affects multiple features.

## Boundaries and future work

English-first, INR-only. Small curated rules cover business websites, catalogue/e-commerce, booking and basic custom-app concepts. There is no comprehensive ontology, NLI, embedding model, AnyJev, probability calibration or measured model-accuracy benchmark. No authenticated sign-off, legal verification, payments, integrations or tamper-proof audit is claimed.

Future sessions should inspect code and current tests, preserve original/answer evidence separately, avoid fabricated requirements, keep secrets server-side, and retain substantial work for the three Round 3 commitments. Never infer deployment or individual contribution from plans.

Planned roles: Vandith Shetty (leader/product), Pravesh Jain (backend/AI), T. Murli (frontend/UX), Gagan Agrawal (validation/testing/docs). Actual individual contributions require team confirmation.
