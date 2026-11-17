---
name: A fixed-step compaction rarely fired on short tasks
kind: finding
attached_to:
  - {to: check-a-setting-by-its-effect, as: evidence+}
---
A compaction set at a fixed step never fired in 18 of 30 runs, which finished first, and in 49 of 60 test templates the shortest correct path ended before that step, so most runs would never compact.

## Sources
- sources/repos/Chuw1__handoff-audit.md: one 30-run development screen of Qwen3-8B on synthetic short tasks; the harness can also compact just before the agent ends

## History
- 2026-11-17 b90: created from the handoff-audit repo
