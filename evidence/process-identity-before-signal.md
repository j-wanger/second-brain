---
name: Check a process's start-time identity before signalling it
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
  - {to: judge-liveness-by-process-identity, as: technique}
---
Identify a process by its pid plus a start time counted since boot, captured once, so wall-clock changes do not move it. Re-check that identity before every signal or setter, not on reads, so a recycled pid is never killed.

## Sources
- notes/items/gh-giampaolo-psutil.md: _get_ident and _raise_if_pid_reused; the docstring calls the check inherently racy
- notes/items/devblogs-microsoft-com-oldnewthing-20110107-00-p-11803.md: Chen: a process ID is freed once the last handle closes, so a recorded ID can later name a stranger; creation time is the safe identity

## History
- 2026-11-16 b36: created from psutil
- 2026-11-17 b77: Sources line from Raymond Chen on process ID reuse
- 2026-11-17 f-b85: also attached as technique to the new idea judge-liveness-by-process-identity (verifier b85, missed, log 12869)
