---
name: No single edit tool won; an agent choosing among them was never worst
kind: finding
attached_to:
  - {to: consolidate-tools-by-task, as: mixed}
---
On four real-file edit tasks, no edit tool won everywhere: a sketch tool took 229 s on a surgical edit, a patch tool was worst on a rewrite (196 s, $0.309), and an agent free to choose always picked right.

## Sources
- sources/repos/razzant__ouroboros.md: devtools/benchmarks/editbench/README.md; one model, 3 runs per configuration; correctness never differed (63/63)

## History
- 2026-11-18 b151: created from the Ouroboros repo study
- 2026-11-18 f-b151: verifier b151 (log 20222): also attached evidence- to consolidate-tools-by-task, since overlapping edit tools did not distract the agent here, which limits the idea's 'overlapping tools can distract'; that statement already says 'can', so it does not assert the disputed part as settled
- 2026-11-18 x: attached both for and against consolidate-tools-by-task; now one mixed attachment (owner ruling: mixed type)
