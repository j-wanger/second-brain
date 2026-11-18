---
type: feature
name: "Size caps without lossy rewrites"
project: second-brain
status: built
implemented_in: ["scripts/store.py", "scripts/fitcap.py", "scripts/lint.py", "scripts/consolidate.py"]
governed_by:
  - {concept: append-only-memory, status: met, how: "Lines past the first 8 Implementations or 6 Sources are kept but not counted, so a cap never forces rewriting another source's line.", check: "./sb lint"}
  - {concept: deterministic-baseline-first, status: met, how: "fitcap repairs an over-cap file by reordering lines shortest first, changing no text, in place of model trims; merge runs it by code.", check: "./sb fitcap"}
  - {concept: guard-the-boundary-out-of-reach, status: met, how: "cap_exempt is set only on main by code when merged or demoted lines cannot fit; lint --agent fails an agent that adds it.", check: "./sb lint --agent"}
  - {concept: bound-durable-records, status: partial, how: "Statements and counted bodies are capped, but uncounted overflow lines grow without limit (max body 276 words on 16 exempt files).", check: "./sb measure"}
---
Statements are capped at 40 words and bodies at 250 (ideas) or 150 (evidence), counting only the first lines; fitcap restores fit by reordering, and exemptions are set by code on main only.

## Gaps
- bound-durable-records: overflow lines and cap_exempt files are unbounded.

## Wanted demoted ideas
- self-granted-gate-exceptions-pile-up (finding on guard-the-boundary-out-of-reach): it is why cap_exempt is set by code on main and refused from agents, since a gate a change can pass by granting its own exception gets passed that way.

## History
- 2026-11-18 r1: created from the capability re-model (as built)
