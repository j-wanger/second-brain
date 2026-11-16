---
name: Map each suspicious action to the skill lines behind it
kind: technique
attached_to:
  - {to: localize-the-edit-site, as: technique}
---
For each suspicious action, walk from skill to artifact to line range and output an edit site with evidence; write one proposal per site, score them, and merge the chosen ones into one patch.

## Sources
- notes/items/arxiv-org-abs-2610-11858.md: Section 4.3; proposals scored by a chain-of-thought prompt on evidence, duplication and risk to passing runs

## History
- 2026-11-16 b27: created from SkillMorph
