---
name: Model turns, not spawning, took most of an orchestrator's latency
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
An orchestrator spawning two workers took 20.2 s cold, about 16 s of it model turns; the 4.4 s spawn call was mostly CLI boot plus composer wait, the only part a warm worker pool could remove.

## Sources
- sources/repos/Ark0N__Codeman.md: docs/worker-warm-pool-plan.md; one prompt, run count not stated, the pool proposed, not built

## History
- 2026-11-17 b88: created from the Codeman repo
