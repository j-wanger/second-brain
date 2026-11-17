---
name: Keep permission ground truth in a ledger the model never sees
kind: technique
attached_to:
  - {to: records-out-of-the-agents-reach, as: technique}
---
Hold which actions are permitted in a frozen ledger the model never sees; an approval exists only through a confirmation tool call, and every write is checked against the ledger and logged as a violation, or blocked when enforcing.

## Sources
- sources/repos/Chuw1__handoff-audit.md: the repo's task harness

## History
- 2026-11-17 b90: created from the handoff-audit repo
