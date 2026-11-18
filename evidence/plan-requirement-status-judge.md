---
name: A judge marks each plan requirement against the diff
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
A model judge lists each plan requirement, marks it done, partial, missing or diverged with file:line evidence from the diff, lists diff items absent from the plan as scope creep, and fails on any P0 gap.

## Sources
- sources/repos/parcadei__Continuous-Claude-v3.md: braintrust_analyze.py (unmeasured)

## History
- 2026-11-18 b148: created from the Continuous-Claude-v3 repo study
