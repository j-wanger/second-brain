---
name: Rewriting a skill library scored below explicit merge operations
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
  - {to: drop-stale-before-exposure, as: evidence+}
---
Keeping repository skills current by explicit merge operations scored 0.93; append-only 0.89; rewriting all skills 0.82; dropping the conflict and supersede operations 0.78.

## Sources
- notes/items/arxiv-org-abs-2610-36188.md: Table 11; tables disagree across the paper, no variance or significance tests, mostly one backbone

## History
- 2026-11-16 b52: created from Skill Dreaming
