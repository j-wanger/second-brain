---
name: Plan an agent's batch on one snapshot; publish all or nothing
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Validate an agent's whole batch of changes, such as review comments, against one snapshot of the live state, and either fail before publishing anything or publish the whole batch, so a rejected item leaves no partial change.

## Sources
- sources/repos/modem-dev__hunk.md: packages/hunk/src/core/review/intents.ts and the comment apply command (unmeasured)

## History
- 2026-11-18 b142: created from the Hunk repo study
