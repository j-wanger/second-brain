---
name: A headless agent CLI compacted only at the context wall
kind: finding
attached_to:
  - {to: persist-state-before-context-loss, as: evidence+}
---
In one probe (200k window), a headless coding-agent CLI let context fill climb to 90% and compacted only on the next turn, landing at 11%; a single over-window message failed its turn cleanly with the session intact.

## Sources
- sources/repos/enes-alatas__spool.md: make e2e-context probe on claude 2.1.238 with haiku; the 30-40% degradation band the same ADR cites is asserted, not measured

## History
- 2026-11-17 b123: created from the spool repo study
