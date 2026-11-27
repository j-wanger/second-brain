---
name: Count an error later recovered as failure coverage
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
In a successful run, check a window around each action for an error state it introduced that was later recovered; count it as failure coverage for localization, not as a product failure.

## Sources
- notes/items/arxiv-org-abs-2610-11858.md: Section 4.2; the error windows are judged by an LLM

## History
- 2026-11-16 b27: created from SkillMorph
- 2026-11-27 improving-the-harness closeout: statement revised per improving-the-harness/1 (sources/owner/2026-11-27-walkthrough-improving-the-harness-1-improvement-triggers.md; review/improving-the-harness-1-idea-rewordings-2026-11-27.md); Atlas recording at the improving-the-harness theme closeout.
