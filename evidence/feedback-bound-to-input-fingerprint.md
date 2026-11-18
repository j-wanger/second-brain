---
name: Operator feedback holds only while the decision's inputs are unchanged
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Bind operator feedback on an advisory decision to a fingerprint of that decision's inputs; feedback recorded against an older fingerprint is reported stale and cannot suppress changed evidence.

## Sources
- sources/repos/githubnext__gh-cao.md: activity/computations/intelligence.mjs and docs/computation-intelligence.md; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
