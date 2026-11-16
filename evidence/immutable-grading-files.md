---
name: Make grading files immutable so the agent can run but not edit them
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Mark the test script, workload and suite files immutable at the filesystem level (chattr +i), so the agent can run the tests but cannot edit them.

## Sources
- notes/items/arxiv-org-abs-2607-19653.md: src/perfagent/workspace.py; unmeasured

## History
- 2026-11-16 b33: created from PerfAgent
