---
name: Assign a failed run's fault to user, agent or environment first
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
  - {to: separate-environment-faults, as: technique}
---
Triage each failed run with a model that, given the gold actions, first decides whether the simulated user, the agent or the environment caused the fault, and only then labels the kind of fault.

## Sources
- sources/repos/sierra-research__tau-bench.md: auto_error_identification.py; the README warns the classifier is a model and may misidentify errors (unmeasured)

## History
- 2026-11-18 b155: created from the tau-bench repo study
- 2026-11-19 b169: also attached to separate-environment-faults (consolidation), kept on verbal-reflection-on-failure: rule 6 sibling of exclude-environment-faults-from-comparisons: decides environment, user or agent fault per failed run; its reflection-triage use stays
