---
name: Runs of identical tool calls predicted failure
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Pass rate fell as runs of identical consecutive tool calls grew, for one agent from 41.9% to 3.2%, so repetition flags a failing run from logs alone.

## Sources
- notes/items/arxiv-org-abs-2606-07682.md: SWE-Marathon 5.2; pooled across tasks, so task difficulty may drive part of it (inferred)

## History
- 2026-11-16 b33: created from SWE-Marathon
