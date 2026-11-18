---
name: Mark regions of an evolved document that step edits cannot touch
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Apply an optimizer's text edits by exact string match, and mark protected regions in the document; an edit that targets a protected region is skipped and reported.

## Sources
- notes/items/gh-microsoft-skillopt.md: SkillOpt's skill.py with SLOW_UPDATE and APPENDIX markers; unmeasured
- sources/repos/SakanaAI__ShinkaEvolve.md: edits only between EVOLVE-BLOCK markers, other code redacted to placeholders; a failed edit returns the closest block, a diff and whether it is editable; unmeasured
- sources/repos/algorithmicsuperintelligence__openevolve.md: edits outside the marked evolve blocks are reverted in code, and a child whose markers changed or whose edits all fell outside is rejected; unmeasured

## History
- 2026-11-16 b22: created from SkillOpt
- 2026-11-17 b105: Sources line from the ShinkaEvolve repo study
- 2026-11-17 f-b111: Sources line from the OpenEvolve repo study, moved from guard-the-boundary-out-of-reach (verifier b111, log 15825)
