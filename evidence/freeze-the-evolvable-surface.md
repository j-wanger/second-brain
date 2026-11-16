---
name: Fix the surface an evolver may edit in code
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
List the paths an evolver may and may not edit in a policy file, pin model and limits in a lock file, and put text markers, including an audit hook, in fixed files so the evolver cannot remove the guard.

## Sources
- notes/items/arxiv-org-abs-2611-03219.md: workspace_policy.yaml (allowed: prompt, agents, model utils; forbidden: tests, environment, runner, model wrappers) and evaluation_lock.yaml

## History
- 2026-11-16 b20: created from the continual harness-evolution paper
