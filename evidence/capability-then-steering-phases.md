---
name: Let early search rounds change code, later rounds only guidance
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
In a harness search, let the first rounds change code and tools, then allow only guidance or hook configuration; a verifier rejects any code change in the later phase.

## Sources
- sources/repos/microsoft__AutoSaddler.md: capability phase of 25 iterations in the full config, 1 in smoke; verification.py rejects Python paths in the steering phase (unmeasured)

## History
- 2026-11-18 b140: created from the AutoSaddler repo study
