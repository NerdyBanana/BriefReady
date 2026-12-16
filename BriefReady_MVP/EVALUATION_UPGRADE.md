16 December 2026 - **Historical: superseded by 0.5.0, see README** (../README.md). Original dated claims below are retained as historical evidence, not current version, feature, test-count, CI or live-release status.

# Evaluation upgrade - local release candidate 0.4.1

Prepared 10 December 2026 on `improve/evaluation`. The deployed release and public `main` branch have not been changed by this upgrade. Preview: http://127.0.0.1:8011. This document describes a local candidate, not features already published at the Render link.

To restart the preview from the repository root: `.\.venv2\Scripts\python.exe -m uvicorn app:app --app-dir BriefReady_MVP --host 127.0.0.1 --port 8011`.

## Changes that can be demonstrated

- Explicit negative requests such as "Do not add payment gateway" stay excluded and do not suggest an add operation. Preservation wording and "not only" remain positive.
- Broader grounded phrases cover members signing into accounts, credit/debit-card payments, hyphenated page counts and number words through ninety-nine.
- ScopeGuard compares an explicit approved page count with a new total or additional pages. Five agreed pages plus three more shows `5 agreed -> 8 proposed / +3 pages`. Increases suggest scope expansion; reductions require revision review; ambiguous counts are not guessed. No amount is calculated from page count automatically.
- After explicit approval, the reviewed total is preserved for the next comparison; five plus three, then two more, becomes eight, then ten. Original client evidence stays separate from the reviewed total.
- Custom deliverables can show a similar-wording candidate with shared terms and the approved statement. The user must explicitly link it. Linking still leaves classification Unclear and clears any quotation; it does not approve or bill work. This is lexical assistance, not general semantic/NLI understanding.
- A contact form "not sending emails" is recognised as a nonbillable fault when the form is in approved scope.
- Clarification asks concrete design/date/budget decisions. The first five questions are visible; all remaining decisions and answers are available in an expandable section. Copying keeps the complete open-question set.
- Approved/request evidence is readable immediately without an opacity fade. All existing palettes, graph controls, local persistence, quotes, approval and export are retained.

## Evidence

The exploratory comparison uses 14 developer-selected regression cases and controls. The deployed-source baseline passed 2; the candidate passed all 14, correcting the 12 selected failures. This is a reproducible before/after regression comparison, not a blind or independent accuracy benchmark. The detailed local evidence is in `outputs/evaluation-before-after.json`.

Reproduce from the repository root in a Git checkout with development dependencies installed: `python BriefReady_MVP/tests/compare_releases.py`. It loads the published source at `1fdb6bf` and the current candidate, disables provider use in all requests, and writes only synthetic test results under ignored `outputs/`.

Twenty new backend cases cover polarity, preserved features, supported phrasings, explicit page growth/reduction/uncertainty, custom candidate review, fault wording and clarification. Four new Chromium cases cover multi-version page totals, explicit candidate matching and reload, expandable answers, and immediate source readability. The complete final suite result is recorded in TEST_REPORT.md.

Gemini was independently probed with synthetic text on the candidate: successful provider status, three accepted requirements, valid source quotes and preserved payment exclusion. No runtime dependency or hosting configuration was added or changed. Source screenshots cover the page delta, fault, match suggestion, priority questions and mobile layout.

## Remaining limits

Unknown domains, complex negation, compound requirements and broad semantic matching still require human review. Page count is the only structured quantity comparison; no units, effort or price are inferred. The wording candidate is a suggestion, not a confidence score. Approvals and data remain local to the browser. Independent user studies, full accessibility, calibrated probabilities and production operation are unverified.

The three Round 3 commitments remain future work: advanced probabilistic clarification, temporal evidence integrity, and cumulative drift/downstream impact. No winning probability or independent quality score is claimed.

## Release boundary

Changes are prepared locally for review. Do not describe this candidate as live or include its features as shipped in a submission until the candidate has been approved for publication, deployed, and verified at the public URL. The existing public app remains available throughout local work.
