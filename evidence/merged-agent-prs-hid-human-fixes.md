---
name: Some merged agent PRs needed a feedback loop or human commits
kind: finding
attached_to:
  - {to: count-feedback-rounds, as: evidence+}
---
Of 364 sampled merged agent PRs, 79.1% had no feedback loop, 7.7% a feedback loop and 7.7% human intervention; human fixes mostly covered missing tests, CI configuration and repo conventions, not core logic.

## Sources
- notes/items/arxiv-org-abs-2605-22534.md: MSR '26, kappa 1.0 for merges; human involvement clustered in two agents' repos (54 of 56 cases)
- sources/repos/cn-eveer__Agentic-PRs-Analysis.md: the poster's merged split (79.1%, 7.7%, 7.7%, 5.5% unknown); one agent's 165 of 167 merged without iteration may reflect repository norms; the fix-content detail is not in the package

## History
- 2026-11-16 b66: created from the agent-PR merge and rejection study
- 2026-11-17 b119: Sources line from the Agentic-PRs-Analysis replication package; statement unchanged
