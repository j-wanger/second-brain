---
name: Fleet rollout defaults to review mode and one repository
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Roll a workflow out to a fleet with narrow defaults: mode is review (writes go to a private review repository), the repository cap is 1, and the admitted count is the smaller of the cap and the rounded-up rollout percentage.

## Sources
- sources/repos/githubnext__gh-cao.md: shared/policy.mjs, shared/control.mjs and docs/rollout-and-routing.md; read, not run

## History
- 2026-11-17 b128: created from the Central Agentic Ops repo study
