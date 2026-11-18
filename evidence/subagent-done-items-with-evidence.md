---
name: Sub-agents get checkable done items and return evidence for each
kind: technique
attached_to:
  - {to: agree-done-before-work, as: technique}
---
Give each sub-agent a brief with at most 8 checkable done items tied to a parent todo; the child writes its acceptance list atomically after each step, and the parent ticks its item only as far as the evidence goes.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/features/subagent-briefs.md (unmeasured)

## History
- 2026-11-18 b151: created from the mu repo study
