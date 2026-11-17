---
name: Re-inject progress notes, time left and latest checks on every model call
kind: technique
attached_to:
  - {to: persist-state-before-context-loss, as: technique}
  - {to: state-budget-standing-each-cycle, as: technique}
---
A context hook appends, on every model call, its progress notes (capped at 6000 characters) marked as notes not instructions, time remaining, a finish-now order near the deadline, and the latest check results tied to a candidate checksum.

## Sources
- sources/repos/Human-Agent-Society__reef.md: recipes/beta/reefine/agent_tools.ts (unmeasured)

## History
- 2026-11-17 b95: created from the Reef repo study
