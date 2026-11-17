---
name: Fault-family knowledge beat a plain prompt; concrete faults did no better
kind: finding
attached_to:
  - {to: brief-generators-by-fault-family, as: evidence+}
---
Killing 1,154 surviving mutants, input generators scored 21.6% from random fuzzing (with 107 false kills), 42.9% from a plain prompt, 61.0% given the fault-family taxonomy and safe-input ceiling, and 57.3% given the concrete mutant diffs.

## Sources
- notes/items/arxiv-org-abs-2609-22220.md: Table 4; an upper bound for the taxonomy rung, which accumulated more suites per problem; each run sampled once over 30 problems, so 61.0% against 57.3% is weak

## History
- 2026-11-16 b56: created from the KernelBench checker study
