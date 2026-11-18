---
name: Answers left in chat lost reward on state-graded tasks
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
In a 60-task sample graded by environment state, agents that answered in chat instead of leaving the environment in the expected state lost reward on several tasks, and the run's own ledger showed empty final answers.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/osworld/METHODOLOGY.md; one run; count of affected tasks not stated; the fix tells the agent the grader inspects state only

## History
- 2026-11-18 b151: created from the Ouroboros repo study
