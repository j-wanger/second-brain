---
name: A stale test command ran zero tests, and a pipe hid the exit code
kind: finding
attached_to:
  - {to: grade-by-world-evidence, as: evidence+}
---
A stale test command in an instruction file ran zero tests in 40/40 runs of one model, and piping its output through tail hid the failing exit code from the agent.

## Sources
- notes/items/arxiv-org-abs-2611-09802.md: Table III

## History
- 2026-11-16 b34: created from the stale instruction files study
