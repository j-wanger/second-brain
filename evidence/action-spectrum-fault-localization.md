---
name: Rank agent actions by spectrum-based fault localization
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
Treat actions as statements and runs as tests; score each action with Ochiai, so actions common in and specific to failing runs rank high and routine reads rank low; take the top 10 as suspects, not causes.

## Sources
- notes/items/arxiv-org-abs-2610-11858.md: Section 4.2, Eq. 9; trajectories normalized into action labels by an LLM plus clustering

## History
- 2026-11-16 b27: created from SkillMorph
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
