---
name: Verification gates caused most pass-to-fail flips after further evolution
kind: finding
attached_to:
  - {to: rescore-earlier-tasks-after-evolving, as: evidence+}
---
Hand-reading 520 trajectories on tasks that flipped from pass to fail: verification conflicts, mostly artifact gates such as rejecting changes outside test files, caused 87.1%; workflow conflicts 8.2%; budget-strategy conflicts 0.6%.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: Sec. 4.2; one team's manual labels with no agreement measure, so the shares are rough

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
