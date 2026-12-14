# Labelled evaluation case format

The current clarification fixtures are in `../BriefReady_MVP/tests/fixtures/round3_clarification_projects.json`. Each case has a unique project `id`, domain `root`, explicit structured `answers` keyed by decision, and the `critical` decision keys expected for that journey. Keep cases for different projects separate. Record who labelled a case, the reason each decision is applicable, and any ambiguity when expanding the dataset; do not invent verified human labels for the existing developer-authored cases.

Existing examples are synthetic development cases, not held-out client evidence or a calibration dataset. Do not count test parameter variants as independently labelled projects. The current eight cases remain eight; this task adds no clarification features or evaluation cases.

Run the existing comparison from BriefReady_MVP with `BRIEFREADY_E2E=1` and `python -m pytest -q tests/test_round3_browser.py -k project_separated`. On Windows set the environment variable in PowerShell first. Results go to `test-results/clarification-evaluation.json`. `CLARIFICATION_METHOD.md` defines the frozen Round 2 reference, controlled answer/status mapping, stopping rule and limits.

Integrity import cases instead describe exported schema/version, remembered checkpoint, deliberate mutation, expected first broken event or payload refusal, expected read-only preview, and whether replacement is allowed. They must assert that current workspace/approved records and totals remain unchanged before explicit replacement, and that restored totals equal the selected export afterward. These adversarial fixtures are not NLP accuracy cases.
