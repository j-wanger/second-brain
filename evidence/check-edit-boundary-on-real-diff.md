---
name: Check a mutation's edit boundary on the real diff
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Glob-match every path in the candidate's actual git diff, not the mutator's claim, against include and exclude lists that always exclude the evaluator and the archive. A violation is recorded as a rejected candidate with no score.

## Sources
- notes/items/gh-simple-agent-lab-rsihub.md: RSIHub's surface.py (35 lines) and the driver's child commit checks; unmeasured
- sources/repos/YanShuo1992__PCE.md: an allowlist and forbidden list fix the evolvable surface; a child whose diff edits outside it is excluded from the archive (unmeasured)

## History
- 2026-11-16 b23: created from RSIHub
- 2026-11-16 b65: Sources line from the Instant Software Factories case study
- 2026-11-17 f-b65: Sources line removed (verifier b65, log 10116): the line was the note's plan for the project's land tool, not something the paper did
- 2026-11-17 b108: Sources line from the PCE repo
