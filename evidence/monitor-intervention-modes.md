---
name: Give a drift monitor modes short of stopping the run
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Let a monitor that detects looping or drift act in one of three modes: silently inject guidance into the agent's next prompt, alert a human, or reframe the task.

## Sources
- notes/items/arxiv-org-abs-2604-13759.md: Cognitive Companion section 4.4 (whisper, surface, autonomous); only the silent mode was run

## History
- 2026-11-17 b74: created from the Cognitive Companion paper
