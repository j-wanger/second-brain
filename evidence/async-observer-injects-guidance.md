---
name: An async observer classifies the run and injects category guidance
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Every k steps, fire an asynchronous model call that classifies the trajectory against a misbehavior taxonomy; after any agent action whose observer result is ready, inject that category's DOs and DON'Ts as a hidden system reminder, never blocking the loop.

## Sources
- notes/items/arxiv-org-abs-2602-17037.md: Wink sections 3.1-3.3, k=5 in the shadow run

## History
- 2026-11-16 b50: created from Wink
