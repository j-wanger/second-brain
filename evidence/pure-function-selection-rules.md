---
name: Write search selection rules as pure functions over a frozen snapshot
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Write admit, replace, archive, evict and migrate rules as pure functions that read a frozen snapshot and return a decision; one owner alone mutates the archive and validates each decision, so rules are swappable and testable without a run.

## Sources
- notes/items/gh-algorithmicsuperintelligence-openevolve.md: population.py's PopulationStrategy hook; unmeasured design
- notes/items/gh-rsi-gear-gear.md: Gear's policy contracts: each a pure function of a view and a keyed deterministic RNG returning JSON state plus operations, so the search resumes and is tested without model calls

## History
- 2026-11-16 f-b20: created from OpenEvolve (verifier b20, log 2433: the item was logged as a refine but not stored)
- 2026-11-16 b23: Sources line from Gear; statement unchanged
