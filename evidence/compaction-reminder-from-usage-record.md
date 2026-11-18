---
name: Remind to compact from real context size, not tool-call count
kind: technique
attached_to:
  - {to: state-budget-standing-each-cycle, as: technique}
---
Trigger a compaction reminder from the context size in the transcript's last usage record (160k on a 200k window, 250k on 1M, again every 60k of growth); tool-call count (50, then every 25) is only a weak fallback.

## Sources
- sources/repos/affaan-m__ECC.md: scripts/hooks/suggest-compact.js; few large reads can fill the window in few calls, many tiny calls barely use it (unmeasured)
- sources/repos/avtak__divan.md: a handover hook reads input plus cache read and cache write tokens from the last assistant usage record and injects one note at 700,000 tokens, then one per 100,000; it never blocks

## History
- 2026-11-17 b110: created from the ECC repo study
- 2026-11-17 b115: Sources line from the divan repo study; statement unchanged
