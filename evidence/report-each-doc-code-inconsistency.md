---
name: Ask the agent to list each doc-code inconsistency it found
kind: technique
attached_to:
  - {to: state-precedence-between-instruction-files, as: technique}
---
In the instruction that sets precedence, also ask the agent to point out in its final reply each inconsistency it found between the documentation and the code, giving a checkable claim and a lead to the stale line.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: second half of the conditions/B_fix.md sentence; never tested apart from the first half

## History
- 2026-11-16 b52: created from the stale instruction files paper
