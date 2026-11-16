---
name: Rank agent actions by spectrum-based fault localization
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in failing runs and specific to them rank high and routine actions such as reading files rank low; take the top 10.

## Sources
- notes/items/arxiv-org-abs-2610-11858.md: Section 4.2, Eq. 9; trajectories normalized into action labels by an LLM plus clustering

## History
- 2026-11-16 b27: created from SkillMorph
