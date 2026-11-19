---
name: For weaker models a skill helped only when invoked, and invocation was unreliable
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
When the skill was invoked the task was done right 11/11, when not 0/25; a trigger-heavy description raised invocation from 2/12 to 7/12 (p=0.087), and a Stop hook removed the dependence on invocation.

## Sources
- sources/repos/intel__dokimi.md: research records X013 and X014; two models; the description effect is not significant

## History
- 2026-11-17 b132: created from the dokimi repository
- 2026-11-19 b169: moved from keep-loaded-context-small to enforce-advice-at-action-points (consolidation): arms are invoked vs not, no standing-context-size arm
