---
name: End a loop only when the agent's exit signal and completion indicators agree
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Treat an autonomous loop as complete only when at least 2 recent completion indicators coincide with the agent's explicit exit signal; force an exit after 5 consecutive exit signals as a safety breaker.

## Sources
- sources/repos/frankbria__ralph-claude-code.md: ralph_loop.sh; indicators accumulate only while the agent sets the signal (unmeasured)

## History
- 2026-11-17 b125: created from the Ralph repo study
