# Browser evidence chain v1

Every successful workspace save appends a typed event and writes state plus chain in **one** localStorage value. Unchanged saves append nothing. The journal has a workspace UUID, schema 1, events and head. Event IDs and logical requirement/source/answer IDs are separate. Events link to the prior event hash; approval and rejection remain explicit workflow actions. Event timestamps are browser-recorded UTC ISO strings with millisecond precision, not trusted time.

The event envelope is `{payload, hash}`. Payload fields are schema, workspace_id, seq, event_id, time, kind, refs, patch, prev and state_hash. `refs` separately lists requirement, source, answer and version IDs. Event payloads are inspectable in History, filtered by requirement. Recorded review changes retain earlier patches and exact source messages. An imported old workspace gets one `legacy.imported` event; no historical hash protection or authentication is invented.

New events also carry optional `links`: typed `{from,type,to}` edges. Sources support requirement-state nodes; answers inform them; state nodes link to stable requirement IDs; review events review states/answers; approval events refer to version nodes, whose successor snapshots explicitly supersede earlier versions and same-requirement states. Rejection has its own event type and never enters the approved-version lineage. The graph can be inspected as readable edges in the requirement-filtered timeline. Existing version-1 events without this optional field keep their original hashes; unknown fields or malformed link types fail verification. The chain sequence and source/answer/review fields remain separate.

## Canonical bytes

Canonical JSON has recursively sorted object keys using JavaScript UTF-16 code-unit ordering, no insignificant whitespace, normal JSON string escaping, and original array order. Its allowed values are null, boolean, string, safe integer, array and object. Unsupported/undefined/non-finite/fractional canonical numbers are rejected. UTF-8 bytes are hashed with SHA-256. The hash field is outside the payload and never hashes itself. The first previous hash is 64 zeroes. Seq starts at 1. Unknown schema versions fail closed.

Workspace numeric values, including monetary decimal inputs, are retained in JSON-string patch values, **not floating canonical numbers**. Each changed top-level property maps to its exact `JSON.stringify` string; null means delete the property. State_hash hashes the canonical sorted map of these JSON strings after replay. For example a rate of 1.25 is the string `"1.25"` in that map. Existing API price totals remain Decimal-generated strings. Canonicalisation never trims/normalises source Unicode, timestamps or quoted content. Lone surrogates use JSON escaping; composed and decomposed Unicode remain distinct. This is a documented versioned format, not a claim of universal JSON canonicalisation compatibility.

## Verification and limits

Verification checks schema, sequence, unique event IDs, previous links, payload digests, replayed state hashes, final workspace state and stored head. It reports the first broken event where possible. A structurally readable but inconsistent saved workspace blocks edits and retains export/recovery access. Commercial transitions roll back in memory when persistence fails. Corrupt structural data retains the existing explicit-clear recovery flow.

Copy/download the current head to a location outside this browser, then paste it during later verification. A retained ancestor checkpoint verifies the anchored prefix and reports later local extensions. A head missing from an otherwise consistent chain indicates truncation, rewriting, a different workspace or a wrong checkpoint. A fully rewritten/rehashed chain and a consistent suffix truncation can pass **without** an external checkpoint. Copying a head from an already altered workspace does not establish an independent anchor. New events after a retained checkpoint are locally consistent, not independently anchored until a newer head is retained.

An exported JSON file can be verified read-only in History without importing it or changing scope. The file limit is 10 MiB. No account, database, remote timestamp service, signature or client authentication is added. Browser access can delete or rewrite all local data. Hashing does not establish legal admissibility. Redaction/deletion changes hashes: retain the original privately or start a clearly separate workspace; never silently rewrite old events. Clear/sample replacement deliberately starts another workspace and invalidates old checkpoint expectations.

Export before downgrading to a client that cannot append this chain format. Such a client must not edit migrated data: old writes can invalidate the retained state commitment. Unknown future schema versions fail verification rather than being silently rewritten. If migration cannot be persisted because storage is full, the UI labels it temporary and retains the original stored value.

Independent Python hashlib vectors cover ASCII, emoji, combining marks and multi-block inputs. Adversarial tests cover altered/deleted/reordered events, schema errors, malformed events, workspace edits, suffix truncation and full rewrite with/without an external head.


## Explicit optional-field canonical vectors

Absent, present and null are distinct. Undefined is rejected, never silently omitted. SHA-256 hashes the exact UTF-8 canonical text below (no trailing newline). These vectors were calculated with Python hashlib; tests compare the browser canonicaliser/hash against these fixed values.

`note` is an illustrative canonicalisation key, not a new workspace field. Import still rejects unknown fields; each real schema field retains its own nullability/type rules.

| Optional note | Canonical JSON | SHA-256 |
| --- | --- | --- |
| absent | `{}` | `44136fa355b3678a1146ad16f7e8649e94fb4fc21fe77e8310c060f61caaff8a` |
| present | `{"note":"reviewed"}` | `3a85ba8120f50af40a5e47707f6cbf2724751f2c967863d6bf7a63c0f4e40846` |
| null | `{"note":null}` | `0cd4101d3beb3cdd08a62cb8508f2a2a0942b290a02d6ba252d5fb481d3ce054` |

## Verified workspace import

History has separate read-only verification and Import controls. Import checks UTF-8 JSON, then invokes the existing verifier on the untouched input before preparing any replacement. The preview shows project, approved-version/event counts, retained head and verification failure (including the first broken event where available). A valid import requires Replace and an explicit confirmation; Cancel and Download current workspace first are available. Replacement is a single localStorage write, guarded against both same-tab edits since preview and stale tabs. Failed persistence leaves the current in-memory/stored workspace intact. Import never calls pricing or approval handlers, appends a new approval, or changes saved totals. Restoring another workspace displays that export's existing prices/approvals; it does not create a new commercial agreement.

Modern schema-1 chains and their head hashes are preserved exactly. Unknown/broken chains are read-only and are never repaired, reordered or re-hashed. A remembered external head is checked before replacement; without it consistent truncation/rewrite can pass, and a remembered ancestor anchors only its prefix. No client identity, trusted time or legal proof is established.

The supported older format is the unversioned pre-chain guest export, not an unknown numbered chain schema. Its staging copy runs the existing Clarifier.sync / Round3.identify / EvidenceChain.append legacy migration, starting one explicitly unverified legacy.imported event. It requires a separate migration opt-in plus replacement confirmation. Earlier approvals/prices remain historical snapshots; no approval event is fabricated. Legacy proposals without a usable quote fingerprint are refused rather than silently changing a proposal. Keep the migrated export for future same-head round trips.

Files above 10 MiB, invalid UTF-8/JSON, duplicate/unsafe keys, nesting above 80, non-finite numeric values and extra fields in known records (including historic event patches) are refused. Dynamic dictionaries such as requirement-key maps still accept supported user keys and values. Raw file inspection is text-only and capped to the first 4,000 characters; the original file remains unchanged. `static/workspace-import.js` owns the import-only schema/parser boundary; ordinary saved-workspace compatibility is retained. Tests: `tests/test_workspace_import.py`; acceptance results: WORKSPACE_IMPORT_VALIDATION.md.
