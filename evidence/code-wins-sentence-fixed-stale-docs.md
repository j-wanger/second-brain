---
name: One precedence sentence moved choices to the code
kind: finding
attached_to:
  - {to: state-precedence-between-instruction-files, as: evidence+}
  - {to: drop-stale-before-exposure, as: evidence-}
---
One user-level sentence saying to follow the existing code when docs disagree, and report each inconsistency, moved 91.4% of choices to the code, with no rewrites and tests passing in 160 of 160 runs.

## Sources
- notes/items/arxiv-org-abs-2610-30571.md: tested only where the file is the stale side; its two parts not separated
- sources/repos/WenJing95__stale-docs-data.md: numbers.md, 658 of 720 choices followed the code with the sentence; 80 valid runs per agent and condition

## History
- 2026-11-16 b52: created from the stale instruction files paper
- 2026-11-16 f-b52: also attached as evidence- to drop-stale-before-exposure (verifier b52, log 7842): one precedence sentence let the newer fact win 91.4% of the time with the stale file still exposed
- 2026-11-17 b108: Sources line from the stale-docs data repo
