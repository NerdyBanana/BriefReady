# BriefReady — three-minute Round 3 demonstration

Presenter budget: 3 minutes, not a measured response-time promise. Use fictional approvals and anonymised synthetic text. Keep **Use Gemini** unchecked for repeatable local rules. Export any real workspace before the demo; never clear someone else's unsaved work.

Preparation: from the repository root run `./start.ps1 -Port 8011` in PowerShell and open http://127.0.0.1:8011/#analysis. Start a disposable guest workspace. Prepare a damaged JSON copy using a rehearsal export: change only `integrity.events[0].payload.kind` to `demo.tampered`, preserving every hash and all other fields. Keep the original export. The verifier accepts a different workspace for read-only inspection. Open the app before presenting; the waking notice cannot appear before its HTML/JavaScript arrives.

## 0:00–0:45 — useful next question, separate from agreement

1. In **Request**, name the project **Round 3 demonstration**, enter **Build a product catalogue.**, then click **Analyse request** → **Continue to clarification**.
2. Under **Resolve the gaps**, open the ordering question's **bits · assumed information gain** disclosure. Point to the calculation and separate `/100` heuristic. Open **Catalogue journey · expert assumptions** to show its assumed scenario weights.
3. In **Scenario answer for orders**, choose **Browse only**, then **Record scenario answer**. The answer is recorded but still Unclear. Click **Review scenario decision** in the recorded scenario card. Untouched checkout questions become irrelevant; no baseline, approval or charge is created.

Win: a reviewed scenario narrows the next questions while evidence and commercial agreement remain separate.

Limit: expert priors are assumptions; the availability policy fix used knowledge of the synthetic held-out result, so those reruns are no longer a clean test. Fresh independent labels and broader validation are still needed; see evaluation/RESULTS.md.

## 0:45–1:25 — detect a changed record

1. Click the footer **History** link (not the scope-comparison History tab). Point to **Local chain consistent** and the displayed hash. Click **Copy chain head** and paste it into **External checkpoint (SHA-256 head)**; also retain it in a separate text file outside browser storage.
2. Click **Verify workspace**: expect **PASS** against that checkpoint. Open **Requirement lineage and event payloads**; select the ordering requirement in **Filter lineage** to show recorded source, answer and planning-review records separately.
3. Under **Verify an exported workspace (read only)**, select the prepared damaged file. Expect **FILE FAIL**, identifying the first broken event. The current workspace stays intact. Do not use the replacement-import control for this step.

Win: changing a retained event breaks verification without changing the working project.

Limit: local hashes prove consistency only; an externally retained head can expose missing/rewritten history, but provides no client authentication, trusted timestamp or legal admissibility.

## 1:25–3:00 — zero net change can still mean two events

1. Go to **BriefReady** → **Brief**. Leave unresolved requirements unresolved. Set **Agreed project price** to **30000**, **Included revision events** to **2**, and the approval note to **Fictional demonstration agreement: two no-charge revision events**. Check **I recorded the client's agreement** and click **Save approved baseline**.
2. In **ScopeGuard**, enter **Add customer login.** → **Analyse changes**. Before classification, point to the unresolved pending match. For this fictional agreement explicitly choose **Included revision** in the change row. This is a presenter-recorded decision, not an AI approval.
3. Click footer **History** → **Latest approved → Pending**. Expect one pending addition and a dashed **Pending proposal** badge. Open **Potential downstream effects**, then **Customer authentication → Access**. Show its double-border **Hypothetical downstream review** badge, **Source basis** and rule explanation. Approved net counts and agreement remain unchanged.
4. Go to **ScopePrice** → **Calculate quotation**. Verify the total remains **₹30,000**, then **Record approved changes** and accept the explicit confirmation. Now the approved net count is **1**, recorded events **1**.
5. In **ScopeGuard**, enter **Remove customer login.** → **Analyse changes** → explicitly choose **Included revision**. Go to **ScopePrice**, calculate, verify **₹30,000**, then explicitly record/confirm approval.
6. In footer **History**, **Original → Latest approved** now shows **0 net requirement changes**, **2 recorded change events**, **2 approval transitions**. Open the scope **History** tab and expand both transitions to show their basis lines. Reload: counts and recorded prices stay the same. Use Left/Right, Home/End on the tab strip to switch with the keyboard.

Win: a reversal disappears from the net result but both reviewed events remain inspectable; pending proposals never enter approved totals.

Limit: counts and downstream paths describe structural review effects, not effort, automatic work, charges or refunds; uncertain matches remain Unclear until separately reviewed.

If a first health/workspace request takes over five seconds after the page loads, the plain **Service may be waking up** notice appears without taking focus and clears when the operation finishes. It is a delay notice, not a diagnosis or uptime guarantee. Do not deliberately wait during the three-minute presentation; automated tests hold requests to demonstrate it deterministically.
