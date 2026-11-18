---
name: An optimizer's longer winning prompts made every later call dearer
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
At matched task-call budget, one prompt optimizer's best prompts were 1.2–7 times longer than a simpler loop's (1953 against about 360 characters on one model), making each task-model call 2–3 times dearer, during search and after deployment.

## Sources
- sources/repos/shangliy__lineage-is-memory.md: benchmarks/evolution/README.md, GEPA 0.0.7 against evolve, gpt-4.1-mini and claude-haiku-5-5, 5 runs per cell

## History
- 2026-11-18 b155: created from the lineage-is-memory repo study
