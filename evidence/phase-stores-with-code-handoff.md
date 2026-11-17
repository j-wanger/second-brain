---
name: Hand off between pipeline phases in code, one store per phase
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Each model pipeline phase writes into its own object through tools, and the next phase's constructor copies only the fields it needs from the previous one, so each phase sees only its own object and no model hands off.

## Sources
- sources/repos/Greenfuze__Spade.md: phase2_source_structure_store.py and stats_log.md; not measured apart from the incremental assembly result

## History
- 2026-11-17 b94: created from the Spade repo note
