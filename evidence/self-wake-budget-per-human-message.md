---
name: Budget the runs a thread starts for itself per human message
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Count the runs an agent's thread schedules for itself in thread metadata, at most 10 per human message; only a new human message resets the count. Record the slot before creating the run, so a failed creation still uses it.

## Sources
- sources/repos/langchain-ai__open-swe.md: openswe/threads/wake_budget.py and the scheduling docs; system messages, wakeups included, do not reset the count; the docs give preventing retry storms as the reason; unmeasured

## History
- 2026-11-18 b137: created from the open-swe repo study
