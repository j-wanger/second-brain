---
name: Derive one variant from the other, then diff their content units
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To change only layout, derive one variant from the other rather than both from a source, then compare their content units (headings, commands, code fences) as sets, flagging over 18% missing or 35% added.

## Sources
- notes/items/arxiv-org-abs-2606-11543.md: SkillJuror behavior-unit-diff.mjs and path-hygiene check, section 3.2

## History
- 2026-11-16 b17: created from SkillJuror
