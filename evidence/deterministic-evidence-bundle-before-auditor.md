---
name: Build a deterministic evidence bundle before the model audits
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Parse session logs with code into a bundle of facts, cut into task episodes by explicit boundary or time gap, before any model auditor reads them; the auditor's claims are scoped to episodes, not whole sessions.

## Sources
- notes/items/gh-qoderai-better-harness.md: harness evidence-bundle and episode-contract.mjs; unmeasured

## History
- 2026-11-16 b47: created from the Better Harness study
