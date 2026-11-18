---
name: Eval noise rose with requests in flight
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Per-task score movement between runs was 0.250 at concurrency 25 against 0.100 at concurrency 8: noise rose with total in-flight requests, so concurrency is a run setting that changes results.

## Sources
- notes/items/gh-skillberry-ai-cap-evolve.md: cap-evolve's MEASUREMENT_FINDINGS.md: tau2 airline, gpt-oss-120b at temperature 0; one benchmark, one model; the note proposes recording in-flight requests beside model and seed
- sources/repos/skillberry-ai__cap-evolve.md: docs/MEASUREMENT_FINDINGS.md: per-task movement between identical arms 0.250 at concurrency 25 and 0.100 at concurrency 8; cause unidentified after four hypotheses were tested and disproved

## History
- 2026-11-16 b23: created from cap-evolve
- 2026-11-18 b156: Sources line from the cap-evolve repo study
