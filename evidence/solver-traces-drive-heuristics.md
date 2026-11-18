---
name: "Solver traces were the key input to good heuristics"
kind: finding
attached_to:
  - {to: practice-on-self-made-tasks, as: evidence+}
  - {to: verbal-reflection-on-failure, as: evidence+}
---
In a cumulative AppWorld ablation, heuristics from exploration alone scored 35.7 mean success against 44.3 with no memory; a further step reached 38.7, solver trajectories then added 15.8 and keeping each only after three straight successes added 4.5, reaching 59.0.

## Sources
- notes/items/gh-illuin-tech-daedalus.md: DAEDALUS ablation as summarised in the note; tables unchecked
- sources/repos/illuin-tech__daedalus.md: blog tables.ts ablation rows A to D; one generation run per row, five inference runs

## History
- 2026-11-16 b28: created, from DAEDALUS
- 2026-11-18 f-b132: statement gains the ablation's numbers and the repo's table line, moved from the dropped rival exploration-only-heuristics-below-no-memory (verifier b132, log 18240)
- 2026-11-18 f-fix-b135: statement names the omitted row B step at 38.7 (verifier fix-b135, log 19021): +15.8 is over row B, not over exploration alone
