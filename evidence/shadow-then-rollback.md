---
name: Run an adopted change in shadow and roll it back on worse outcomes
kind: technique
attached_to:
  - {to: note-is-a-bet, as: technique}
  - {to: stage-harness-change-live, as: technique}
---
An adopted harness change goes live as shadow, is promoted only after explicit verification on real tasks, and is rolled back if corrections, incomplete turns or tool errors rise above baseline; its source lesson retires after two failures.

## Sources
- notes/items/gh-icyaaaww-dsh-soul.md: shadow and rollback in the evolve flow (unmeasured)

## History
- 2026-11-16 b21: created from dsh-soul
- 2026-11-19 b168: attached to stage-harness-change-live as technique (promotion pass): shadow, promotion on real tasks, rollback on worse outcomes; the lesson-retirement clause stays with note-is-a-bet
