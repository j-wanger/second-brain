---
name: Deduplication kept skill content; untyped compression lost it
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
In ablation, deduplicating references alone kept retention at 1.000, while compressing without paragraph type labels dropped retention 6.8 points, the largest ablation loss.

## Sources
- notes/items/arxiv-org-abs-2603-29919.md: SkillReducer ablation

## History
- 2026-11-16 b32: created from SkillReducer
