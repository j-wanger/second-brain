---
name: Each tool output line names the one next action
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
End every output line of a tool the agent polls with one named next action (wait, fix, approval, enqueue, merge, re-arm, done), so the agent need not remember the protocol.

## Sources
- notes/items/gh-prime-radiant-inc-shepherd-pr.md: next= field from next_action in pr-settle.py; unmeasured

## History
- 2026-11-16 b38: created from shepherd-pr
