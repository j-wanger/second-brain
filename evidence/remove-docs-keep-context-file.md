---
name: Delete a repository's docs but keep its context file
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To test whether a context file only repeats a repository's documentation, run an arm that deletes the docs files and folders but backs up and restores AGENTS.md and CLAUDE.md.

## Sources
- sources/repos/eth-sri__agentbench.md: agentbench.py; the no-documentation ablation

## History
- 2026-11-17 b123: created from the agentbench repo study
