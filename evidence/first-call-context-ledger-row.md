---
name: Record first-call context per trial, cache tokens included
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
For each trial write one ledger row recording first-call context (uncached input plus cache write plus cache read), token kinds, turns and wall time, so the cost of always-loaded context is visible per run.

## Sources
- notes/items/harnesstax-github-io.md: harnesstax-replication scripts/first_call.py
- notes/items/gh-promtengineer-context-rot-lab.md: logs first-prompt tokens, total prompt tokens and cache rate per run, to show what each context element costs

## History
- 2026-11-16 b32: created from HarnessTax
- 2026-11-16 b60: Sources line from context-rot-lab; statement unchanged
