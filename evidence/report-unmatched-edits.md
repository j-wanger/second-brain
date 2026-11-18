---
name: Report edits that changed nothing apart from applied and rejected ones
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
---
List edits that matched nothing in the document as unmatched, beside applied and gate-rejected edits, so a night reporting zero edits is not mistaken for an idle optimizer.

## Sources
- sources/repos/microsoft__SkillOpt.md: skillopt_sleep/memory.py, where learned memory sits in a marked region and duplicate adds are skipped (unmeasured)

## History
- 2026-11-18 b141: created from the SkillOpt repo study
