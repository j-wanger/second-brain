---
name: Learn bug injection from people's wrong and accepted submissions
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Pair one person's accepted and wrong-answer submissions to the same task, keep pairs at least 70% similar, and train an injector to emit a line diff, so planted bugs mimic real human mistakes.

## Sources
- notes/items/arxiv-org-abs-2606-29088.md: MegaBugFix Sec. 3.1-3.2, Project CodeNet pairs, black-formatted, 10,310 pairs kept

## History
- 2026-11-17 b70: created from MegaBugFix
