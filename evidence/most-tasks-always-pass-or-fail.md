---
name: Only 17.7% of tasks had mixed outcomes across repeat runs
kind: finding
attached_to:
  - {to: judge-eval-by-signal-to-noise, as: evidence+}
---
Over 45,769 issue-resolution tasks with up to 8 runs each by one agent, 49.8% always passed, 32.5% always failed and only 17.7% were mixed.

## Sources
- notes/items/arxiv-org-abs-2608-18280.md: CoderForge-Preview trajectories, Qwen3-Coder-480B in OpenHands, Python repositories only

## History
- 2026-11-17 b79: created from the issue-resolution difficulty paper; most items carry no signal for separating runs of one agent
