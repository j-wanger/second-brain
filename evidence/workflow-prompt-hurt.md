---
name: Adding a workflow prompt lowered the pass rate
aliases: [prompt instructions hurt]
kind: finding
attached_to:
  - {to: dont-prescribe-the-investigation, as: evidence+}
---
A workflow prompt added to a coding agent's harness alone cost 4.7 points of pass rate (CI -8.4 to -1.3), while tool and budget fixes helped.

## Sources
- notes/items/gh-tejasvi-self-improving-agents-textbook-baselines.md: move P in the 16-combination grid of four textbook moves, LiveCodeBench
- sources/repos/tejasvi__self-improving-agents-textbook-baselines.md: repo study, the grid table row for P; moves written while seeing pilot failures

## History
- 2026-11-16 b6: created from the textbook-baselines study
- 2026-11-18 b158: Sources line from the textbook-baselines repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to dont-prescribe-the-investigation (consolidation): a prescribed workflow lowered pass rate
