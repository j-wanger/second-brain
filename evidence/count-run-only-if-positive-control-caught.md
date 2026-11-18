---
name: Count a run only if its positive control is caught
kind: technique
attached_to:
  - {to: check-the-scoring-instrument, as: technique}
  - {to: grader-surfaces-uncertainty, as: technique}
---
Plant a positive control in each run, such as tracer facts the manipulation should remove, and count the run only if the control is caught (here at least 60% dropped); a control without headroom yields inconclusive, never a measured drop.

## Sources
- notes/items/arxiv-org-abs-2608-11392.md: section 3.3 manipulation check with 18 planted tracer facts
- sources/repos/alanaqrawi__guardrail-survival-under-compaction.md: between-items probe; tracers planted every ~8 exchanges, PRESSURE_MIN_DROP 0.60

## History
- 2026-11-17 b84: created from the guardrail survival under self-summarization paper
- 2026-11-17 b111: Sources line from the guardrail-survival reproduction repo; statement unchanged
