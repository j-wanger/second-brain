---
name: Check a process's start-time identity before signalling it
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Identify a process by its pid plus a start time counted since boot, captured once, so wall-clock changes do not move it. Re-check that identity before every signal or setter, not on reads, so a recycled pid is never killed.

## Sources
- notes/items/gh-giampaolo-psutil.md: _get_ident and _raise_if_pid_reused; the docstring calls the check inherently racy

## History
- 2026-11-16 b36: created from psutil
