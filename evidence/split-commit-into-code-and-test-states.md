---
name: Build test-update tasks by splitting a real commit into code and test parts
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Split each real commit's diff into production-code and test-file parts. The agent sees the repository with only the code changes applied; the developer's full commit, test edits included, is the ground truth.

## Sources
- sources/repos/iSEngLab__TEBench.md: diff_filter sorts each file diff by whether its path is a test file; version V-0.5 is the agent's starting state

## History
- 2026-11-17 b132: created from the TEBench repository
