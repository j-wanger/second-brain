---
name: A classifier picks which history units the summarizer gets
kind: technique
attached_to:
  - {to: learn-the-context-policy, as: technique}
---
At compaction, a classifier scores each old history unit, with a tool call and its result scored separately; units at or above 0.5 go to the summarizer and the rest stay as labelled retained history.

## Sources
- sources/repos/narumiruna__pi-extensions.md: pi-typesafe-compact evaluator.ts and README; the README says it does not force a call and its result to share one decision; unmeasured

## History
- 2026-11-18 b143: created from the pi-extensions repo study
