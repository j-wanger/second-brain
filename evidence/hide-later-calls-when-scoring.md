---
name: Hide later sibling calls when scoring a proposed call
kind: technique
attached_to:
  - {to: score-decisions-as-made, as: technique}
---
When a monitor scores one of several tool calls proposed together, remove the calls proposed after it, so the verdict on call k does not depend on calls k+1 to n.

## Sources
- notes/items/gh-metr-inspect-agents.md: METR action monitor's hide_later_calls; unmeasured

## History
- 2026-11-16 b22: created from METR inspect-agents
