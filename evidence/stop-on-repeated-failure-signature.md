---
name: Stop a feedback loop when the same failure repeats
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Fingerprint each failure or warning fed back to an agent; when the same signature repeats (twice for one stop hook, three times in a row for one reviewer), stop the loop and report blocked instead of resending it.

## Sources
- notes/items/gh-blader-taskmaster.md: proposed from the hook's dedupe; one continuation per failure signature, BLOCKED on a repeat (unmeasured)
- notes/items/gh-nicobailon-pi-subagents.md: the watchdog declares a stalemate after three identical warnings in a row and ends the turn

## History
- 2026-11-16 b14: created from Taskmaster
- 2026-11-16 b14: Sources line from pi-subagents; statement (this batch's own item) widened to cover a reviewer's repeated warnings
