---
name: Mark regions of an evolved document that step edits cannot touch
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Apply an optimizer's text edits by exact string match, and mark protected regions in the document; an edit that targets a protected region is skipped and reported.

## Sources
- notes/items/gh-microsoft-skillopt.md: SkillOpt's skill.py with SLOW_UPDATE and APPENDIX markers; unmeasured

## History
- 2026-11-16 b22: created from SkillOpt
