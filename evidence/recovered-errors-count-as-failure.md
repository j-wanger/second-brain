---
name: Count an error later recovered as failure coverage
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
In a successful run, check a window around each action for an error state it introduced that was later recovered; count that occurrence as failure coverage, so recovered mistakes are not exonerated.

## Sources
- notes/items/arxiv-org-abs-2610-11858.md: Section 4.2; the error windows are judged by an LLM

## History
- 2026-11-16 b27: created from SkillMorph
