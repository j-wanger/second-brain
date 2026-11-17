---
name: Put the current test output in the agent's start prompt
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
At start, put the trimmed output of running the tests on the current code into the system prompt, and state the tool's shortcut features as plain sentences. Unmeasured.

## Sources
- notes/items/arxiv-org-abs-2503-21557.md: debug-gym agent prompt; shortcut features are restored breakpoints and auto-list

## History
- 2026-11-17 b74: created from debug-gym
