# BriefReady 0.5.1 — guided judge demonstration

Budget: about three minutes of presenter actions, not a measured latency promise. Use fictional approvals only. Export existing work first. Open [the live app](https://briefready-mvp.onrender.com), or run `.\start.ps1 -Port 8011` and open http://127.0.0.1:8011. Existing free-hosting/waking notices apply; the app cannot show a notice before its scripts arrive.

## 0:00–0:35 — Analyse and inspect evidence

1. On Overview click **Start guided example**. Confirm replacement only if intentionally discarding the working draft. Project is **Boutique Website**, with the exact detailed Bengaluru boutique message. **Use Gemini** is OFF. Loading it has not analysed, saved or approved anything.
2. Click **Analyse request** yourself. Observed rules-only output: **3 Confirmed / 5 Unclear / 7 Missing**. Approximate budget, quick launch and premium styling still need review. Scenario comparison is available in Decisions; no scenario is selected automatically.
3. The guide advances to **Inspect evidence**. Click **Take me there**, then open **Evidence** under a requirement to inspect its actual quotation. Alternatively select a graph node in Decisions. Guide completion is an interaction reminder, not client agreement.

## 0:35–1:00 — Clarification win

4. Click **Take me there** for **Questions**. Open the first question's **bits · assumed information gain** explanation. Point to assumed answer weights and the separate `/100` heuristic; show **Catalogue journey · expert assumptions** and **Defer question**.
5. The first three questions from the untouched detailed message are: **Will customers buy online or only browse the catalogue?**, **What is the agreed budget?**, **What exact launch date and review milestones should we agree?**
6. In **Scenario answer for orders**, choose **Other / undecided**, then click **Record scenario answer**. This records an unresolved answer. The separate **Review scenario decision** action exists for reviewed decisions; do not claim undecided resolved scope. No baseline or price changes.

Win: the next question has an inspectable reason and answer record, separate from agreement. Limit: priors are expert assumptions, not calibrated confidence; synthetic AI-labelled evaluation and the reused held-out set do not establish general accuracy.

## 1:00–1:45 — Baseline and pending drift win

7. Click **Take me there** for **Baseline**. Review brief and commercial terms. For this fictional exercise keep price **30000** and included revision events **2**, tick **I recorded the client's agreement**, then click **Save approved baseline**. Only this action records V1.0; unresolved requirements remain unresolved.
8. In ScopeGuard click **Load example change request**, then **Analyse changes**. The loader stages the exact supplied login/favourites, cart/card payments, deep-green colour and three-extra-pages message; it does not save or compare it by itself.
9. Before review, actual suggestions are **Additional request: Unclear**, and **Customer authentication / Shopping cart / Online payments / Design / Pages: Potential scope expansion**. Pending drift: **0 added, 0 removed, 0 modified, 0 exclusion changes, 6 unresolved**; approved net stays **0**. These are conservative suggestions. Inspect the generic Additional request's source: acknowledgement wording can produce an extra unresolved row and needs careful review.
10. Open footer **History**, then **Latest approved → Pending** to show unresolved matching outside the agreement. Expand the guide's **Show all steps** to return to ScopeGuard. Review every row yourself. For this synthetic rehearsal only: classify the generic row **Clarification**, Design **Included revision**, and auth/cart/payment/pages **Scope expansion**. Record reasons. A clarification is retained in approved records if later approved; it is not automatically discarded as a non-deliverable. Real work requires its own agreement.

Win: pending/unresolved work stays outside approved scope and price, with source-backed downstream review after classification. Limit: coverage is curated; uncertainty is not a cost estimate, and graph size never sets price or effort.

## 1:45–2:20 — Explicit quote and approval

11. Click **Take me there** for **ScopePrice**. Review all amounts. Explicitly select auth **5000**, cart **4000**, payment **7000**, pages **1500**. Page pricing is one fixed reviewed line item, not automatically 1500 per page. A selected row without an amount correctly blocks calculation until a reviewed amount or classification is supplied.
12. Click **Calculate quotation**. These fictional choices with no discount produce **47500** (30000 + 17500). It is a proposal only. Click **Record approved changes** and accept confirmation only for the demonstration. This creates V1.1; no payment is collected.

The secondary **Or load the original sample** remains unchanged. Its original auth/cart/payment demonstration totals 46000, or 44400 with a 10% discount on additional work. The detailed example adds a separate page line.

## 2:20–3:00 — Integrity win and history

13. In History click **Verify workspace**: expect **PASS** for the unchanged chain. Click **Copy chain head** and retain it outside this browser. An external head is required to detect a later consistent rewrite or missing suffix; an ancestor anchors only its prefix.
14. Open all three Scope comparison tabs: **Original → Latest approved**, **Latest approved → Pending**, **History**. Show separate net requirement counts, recorded event counts and approval transitions. Open an effect to read source/rule basis. The explicit synthetic review above yields **6 additions** in approved records, including the generic clarification row; these are structural records, not six automatic charges.
15. Reload to show saved versions and guide progress. **Hide**, **Show walkthrough**, **Show all steps / Show current step only**, and **Restart walkthrough** affect only the separate guide key. Restart does not clear the project or re-run actions. An unsaved draft can be lost on reload before analysis/save; demonstrate reload after saving.

Win: source, answer, reviewed agreement and change history can be checked separately. Limit: hashes show local consistency only; they do not authenticate a client, provide trusted time or establish legal admissibility. Pre-chain history stays unverified.

Optional tamper rehearsal: export JSON, copy it, and change only `integrity.events[0].payload.kind` to `demo.tampered`, preserving hashes. In **Verify an exported workspace (read only)** select that copy: expect **FILE FAIL** naming the first broken event; the workspace stays intact. Replacement import separately previews/verifies and requires confirmation. For add/remove reversal and broader rehearsal see [ROUND3_DEMO.md](../BriefReady_MVP/ROUND3_DEMO.md).

No independent human validation is recorded yet. Scripted Chromium checks do not certify all accessibility or browsers. Docker execution and green CI are not established by this walkthrough. No new hosting, accounts or database are required.
