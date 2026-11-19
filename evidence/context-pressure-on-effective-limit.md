---
name: Grade context pressure against the window left after fixed overheads
kind: technique
attached_to:
  - {to: one-fullness-measure-for-context-actions, as: technique}
---
Compute an effective limit as the model limit minus system overhead, tool schema tokens, output reserve and a safety margin, and grade usage against it with soft, urgent and hard thresholds at 0.60, 0.75 and 0.85.

## Sources
- sources/repos/Homy-Xu__MemTrace.md: src/memtrace/context_runtime/pressure.py (unmeasured)

## History
- 2026-11-17 b95: created from the MemTrace repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to one-fullness-measure-for-context-actions (consolidation): one effective-limit fullness measure drives soft, urgent and hard thresholds
