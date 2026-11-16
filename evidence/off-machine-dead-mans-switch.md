---
name: Schedule an outside alert that fires only if the process stalls
kind: technique
attached_to:
  - {to: limits-outside-the-agent, as: technique}
---
When a wait starts, schedule a delayed alert on an outside server and keep replacing it under the same ID; it fires only if the process hangs, sleeps or dies, which an in-process notifier cannot catch.

## Sources
- notes/items/gh-binwiederhier-ntfy.md: ntfy's delayed messages replaced by sequence ID act as a dead man's switch; proposed for builder, review and CI waits, not yet built

## History
- 2026-11-16 b12: created from ntfy
