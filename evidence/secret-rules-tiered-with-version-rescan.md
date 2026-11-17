---
name: Rescan when the secret rules change
kind: technique
attached_to:
  - {to: propagate-invalidation, as: technique}
---
Store the version of the secret-scanning rules beside the scan results; a change of rules version forces a rescan of what was already scanned.

## Sources
- notes/items/gh-kenn-io-agentsview.md: agentsview's stored rules version (read in code; unmeasured)

## History
- 2026-11-16 b46: created from agentsview
- 2026-11-16 f-b46: narrowed to the rules-version rescan (verifier b46, log 6634); the tier split is now the technique run-noisy-rules-only-on-request on checks-judged-by-action
