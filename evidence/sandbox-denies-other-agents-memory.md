---
name: An OS sandbox keeps each agent out of other agents' memory
kind: technique
attached_to:
  - {to: agent-writable-state-is-attack-surface, as: technique}
---
Wrap each shell command in an OS filesystem sandbox that denies reads and writes to every agent's memory tree, then carves the current agent's own memory back out; memory-maintenance workers run with writes denied everywhere else.

## Sources
- sources/repos/letta-ai__letta-code.md: src/sandbox/policy.ts and AGENTS.md, Seatbelt or bwrap; repo, home and tmp stay writable and the network open (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study
