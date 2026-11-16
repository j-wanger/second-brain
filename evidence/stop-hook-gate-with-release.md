---
name: Block the agent's stop while gates are unmet, with a no-progress release
aliases: [stop hook gate]
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
A stop hook blocks an agent session from ending while its gates are unmet or stale, releases after 6 blocks with the same gate fingerprint, allows the stop on any internal error, and skips gates whose inputs are unchanged.

## Sources
- notes/items/gh-kensuh-open-agent-harness.md: a 183-line hook in one harness; read, not run (unmeasured)

## History
- 2026-11-16 b9: created from open-agent-harness
