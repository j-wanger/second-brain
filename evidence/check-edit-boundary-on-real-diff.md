---
name: Check a mutation's edit boundary on the real diff
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Glob-match every path in the candidate's actual git diff, not the mutator's claim, against include and exclude lists that always exclude the evaluator and the archive. A violation is recorded as a rejected candidate with no score.

## Sources
- notes/items/gh-simple-agent-lab-rsihub.md: RSIHub's surface.py (35 lines) and the driver's child commit checks; unmeasured
- notes/items/arxiv-org-abs-2610-36254.md: the note's proposal to flag any agent diff that deletes a test or touches CI workflows unless the brief lists it, after agents loosened checks (inferred, untested)

## History
- 2026-11-16 b23: created from RSIHub
- 2026-11-16 b65: Sources line from the Instant Software Factories case study
