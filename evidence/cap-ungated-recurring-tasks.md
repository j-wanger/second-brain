---
name: Cap ungated recurring tasks and back off failing gates
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
Refuse an ungated recurring task that fires more than 4 times a day; back a failing gate script off 2, 4, 8 up to 60 minutes, and pause the series after 8 consecutive failures.

## Sources
- sources/repos/nanocoai__nanoclaw.md: scheduling/create.ts and recurrence.ts; unmeasured

## History
- 2026-11-18 b143: created from the nanoclaw repo study
