---
name: A world-model memory adapter beat stateless and in-context baselines on drifting streams
kind: finding
attached_to:
  - {to: memory-can-raise-task-outcomes, as: evidence+}
---
On two CL-Bench streams whose environment changes, a world-model memory adapter beat stateless, in-context and prompt-only baselines: 0.795 against 0.400, 0.580 and 0.470 on database questions; 3.08 against 1.76, 2.51 and 1.65 bb/hand at poker.

## Sources
- sources/repos/Infini-AI-Lab__hermit.md: CL-Bench database (40 questions, schema drift) and exploitable poker; GLM 5.3 Flash, five stream orders, one run per order; baselines are the benchmark's own systems; a reflection bank scored 0.780 on database

## History
- 2026-11-17 b96: created from the Hermit repo's CL-Bench examples
