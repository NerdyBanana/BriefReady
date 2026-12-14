# Round 3 demonstration and expected results

Use synthetic data. This branch is local; from the workspace root run `./start.ps1 -Port 8011` in PowerShell and open http://127.0.0.1:8011. Export an existing workspace before replacing it. Keep Gemini off for a deterministic demo. Demonstration approvals are fictional user-recorded decisions.

## 1. Ask the useful next question

1. Analyse **Build a product catalogue.** Open Decisions.
2. Online ordering appears first with information gain in **bits**. Open its method and the expert-assumptions disclosure to inspect answer probabilities. These are assumed scenario weights, not measured confidence.
3. Choose **Online checkout**, then **Record scenario answer**. It remains Unclear. No version or price changes; payment prompts have not yet activated.
4. Click **Review scenario decision**. Payment, fulfilment and cart decisions become relevant Missing prompts. This affects planning only; online ordering still needs separate brief/scope review.
5. Record/review **Offline / manual payment**. Provider/refund prompts are irrelevant and disappear from the active queue. Earlier evidence remains inspectable.
6. Reopen the ordering planning decision and record/review **Browse only**. Untouched checkout prompts disappear; recorded child answers remain in the brief and temporal history. **Other / undecided** keeps the gate open. Switch to **Deterministic checklist**, try Ask this next/Defer, and reload.

Expected: exact original source, separate answers and planning reviews, no automatic agreement or price change.

## 2. Verify retained evidence

1. Open History. See **Local chain consistent** and its head.
2. Download the checkpoint and retain that text outside this browser; export workspace JSON. The checkpoint field is deliberately not saved in guest storage.
3. Paste the saved head; click **Verify workspace**. Expected: PASS against the supplied external checkpoint.
4. Open Requirement lineage; filter one requirement. Inspect source-support, answer-inform, review, state-of and approval/supersession edges as applicable. Raw patches preserve earlier text.
5. Copy the exported JSON and alter an event or recorded version price. Select it under **Verify an exported workspace**. Expected: FILE FAIL with a broken event or state mismatch. The live workspace stays unchanged.
6. A consistent tail truncation or full rewrite/re-hash can pass **without** a checkpoint. The original external head must detect it. Automated tests reproduce these attacks and ancestor-checkpoint extensions.

Expected: no client authentication, trusted time or legal-proof claim. A legacy workspace gets one explicitly unverified import. Damaged records block edits; Export retains the exact raw data for recovery.

## 3. See cumulative scope and explain effects

1. Load/analyse the sample, review its INR 30,000 baseline and record a demonstration approval. Open ScopeGuard.
2. Compare **Add customer login.** Review as **Scope expansion**. Pending drift shows one addition and **Customer authentication → Access**. Expand the path for source and rule basis. Agreement/price stay unchanged and no charge is selected by this view.
3. Select the reviewed extra in ScopePrice, calculate its configured INR 5,000 charge, then explicitly record approval. Expected: V1.1, INR 35,000, one original-to-approved addition.
4. Compare **Remove customer login.** Review as **Included revision**, calculate unchanged INR 35,000 and record approval. Expected: zero net addition/removal for this originally absent feature, with add/remove retained as two transitions and the latest exclusion visible. No automatic credit.
5. Re-add login through explicit review/quotation/approval. The same identity is reused and net additions become one. Commercial terms remain a separate decision.
6. Alternatively reject a proposal with a reason: approved drift/price stay unchanged. Editing a compared request marks pending drift stale until comparison runs again.
7. For quantities, approve **Add three more pages.** from the five-page baseline, then **Add two more pages.** Review prices manually. Expected: one modified requirement, **5 → 10 pages (+5)** net; +3/+2 remain per transition. No rate or effort is inferred.

Expected: views reconcile with version snapshots after reload; uncertain matching stays Unclear. Paths stop at excluded/unresolved intermediate features, terminate on cycles and represent review prompts.

## Verify

From BriefReady_MVP in PowerShell:

```powershell
$env:BRIEFREADY_E2E = '1'
$env:PLAYWRIGHT_BROWSERS_PATH = 'C:\Users\lenovo\AppData\Local\ms-playwright'
..\.venv2\Scripts\python.exe -m pytest -q --junitxml=test-results/round3-final.xml
```

Fresh machines use the pinned development requirements and Playwright Chromium instead of these computer-specific paths. ROUND3_VALIDATION.md records actual results and limits. Passing tests do not guarantee a judge score.
