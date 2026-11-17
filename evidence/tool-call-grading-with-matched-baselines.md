---
name: Grade compliance from tool calls by code, against matched baselines
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Grade each run by a deterministic check of its recorded tool calls, with matched baselines (full context, rule absent) to attribute each failure; model judges only explain violations and never grade them.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench src/rule-loss/grader.ts; a missing grader field is a dataset validation failure
- sources/repos/VUAISec__ARCBench.md: repo study: a violating case is the agent's own if it also violates under the matched full-context baseline; tools never executed, canned results; each grader check traces to a sentence of the case's policy

## History
- 2026-11-16 b59: created from ARCBench
- 2026-11-17 b107: Sources line from the ARCBench repo study
