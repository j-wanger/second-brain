---
name: Kill a stuck headless agent with an idle timer and an absolute cap
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Run a headless agent CLI under two timers: an inactivity timer reset on every output line, and an absolute cap on the whole run; either one firing kills the process.

## Sources
- sources/repos/codeprakhar25__context-files-coding-agents.md: harness defaults of 1800 s idle and 7200 s absolute, settable by environment variable (unmeasured)

## History
- 2026-11-17 b119: created from the context-files-coding-agents repo study
