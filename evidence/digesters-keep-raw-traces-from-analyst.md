---
name: Digester subagents read the traces so the analyst never does
kind: technique
attached_to:
  - {to: fan-out-only-for-separable-work, as: technique}
---
Read-only digester subagents each inspect one trajectory and return structured conclusions; the analyst never reads raw traces and aggregates the digests into failure modes, capability gaps and success habits.

## Sources
- sources/repos/google-research__rrsi.md: rrsi/analyst.py and digester.py; unmeasured

## History
- 2026-11-17 b129: created from the RRSI repo study
