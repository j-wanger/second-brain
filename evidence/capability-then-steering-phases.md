---
name: Let early search rounds change code, later rounds only guidance
status: dropped
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
In a harness search, let the first rounds change code and tools, then allow only guidance or hook configuration; a verifier rejects any code change in the later phase.

## Sources
- sources/repos/microsoft__AutoSaddler.md: capability phase of 25 iterations in the full config, 1 in smoke; verification.py rejects Python paths in the steering phase (unmeasured)

## History
- 2026-11-18 b140: created from the AutoSaddler repo study
- 2026-11-18 f-b140: dropped (verifier b140, log 19165): a schedule that narrows what later rounds may edit is the opposite of the idea's 'keep the edit space open', so it is not a way of carrying it out; now a bound: line on regularize-search-moves
