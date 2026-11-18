---
name: Tool output was cut to nothing in a band where compaction never fired
kind: finding
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: evidence+}
---
A tool-output budget hit zero at about 70% context fullness while compaction waited for 80%; in that band every tool result, including spawn handles, became a placeholder, and coordinators stalled indefinitely.

## Sources
- sources/repos/eous__turnstone-memory.md: field report from two users, verified on main; the 70% figure needs max_tokens at least a quarter of the window

## History
- 2026-11-17 b123: created from the turnstone-memory repo study
