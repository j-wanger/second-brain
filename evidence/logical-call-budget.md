---
name: "Budget a run in logical model calls, not provider retries"
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Cap a run by a budget of logical model calls, default 300, counting each top-level solver or compaction request once and not provider retries inside it; raise before the call that would exceed it, beside a separate step limit.

## Sources
- sources/repos/SYSUSELab__RepoNorm.md: runner/logical_call_budget.py and docs/experiments.md (unmeasured)

## History
- 2026-11-17 b104: created from the RepoNorm repo study
