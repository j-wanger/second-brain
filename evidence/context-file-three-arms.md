---
name: Test a repository context file as none, generated and human arms
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
Evaluate a repository's agent context file in three arms: none (delete every AGENTS.md and CLAUDE.md before the run), generated (the agent writes one first with its own init prompt, used verbatim) and human (restore the repository's file from git history).

## Sources
- sources/repos/eth-sri__agentbench.md: agentbench.py, init_planner.py; one experiment swaps which agent's init prompt is used

## History
- 2026-11-17 b123: created from the agentbench repo study
