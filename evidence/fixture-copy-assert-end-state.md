---
name: Grade a coding case on its workspace's end state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Copy the case's repository fixture into a fresh temp folder and commit it as a baseline; after the run, assert on the workspace's end state (a command's exit code, the number of files changed) plus turn, cost and latency budgets.

## Sources
- sources/repos/cryer__agent-eval.md: runner.py and assertions.py; unmeasured

## History
- 2026-11-17 b120: created from the agent-eval repo study
