# Round 3 decision log

## 2026-12-14 — stable identities and preserved sources

Browser-local guest storage, expert-assumption priors with deterministic fallback, and an externally retained chain head are user decisions. No infrastructure or commercial engine change is needed.

`rid` is a workspace UUID for a logical requirement; `key` remains a domain/matching key and `id` a display label. The registry reuses identities for the same reviewed key, including removal/re-addition. Different custom keys are not semantically merged. Explicit custom match review reuses the chosen key's identity while classification stays Unclear. Legacy snapshots are linked only by existing exact keys; this does not retrospectively authenticate them.

Source messages have separate immutable IDs and exact text. Answers receive separate IDs. Highlighting converts code-point offsets using Array.from and validates the exact quotation before displaying a mark. Neither identities nor highlights approve work or calculate money.

Baseline before changes: `BRIEFREADY_E2E=1`, 154 passed (139.92s); one existing Starlette/HTTPX deprecation warning.
