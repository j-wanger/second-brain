---
name: "Broken constraints and false self-reports led visible agent failures"
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
  - {to: grade-by-world-evidence, as: evidence+}
---
Among user-visible coding-agent failures: constraint violation 38.33%, misread intent 26.95%, inaccurate self-report 22.58%, faulty code 17.82%. The top cause was plain instruction-following failure (36.49%); the log could not explain 26.85%.

## Sources
- notes/items/arxiv-org-abs-2605-29442.md: opt-in logs of early adopters; model-labelled, cause labels 0.72 accurate
- notes/items/arxiv-org-abs-2605-29442.md: constraint violation 49.49% of failures in CLI sessions against 32.26% in IDE sessions; not causal, agent and task mix tangled
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster; constraint violation 38.3% and inaccurate self-report 22.6% of 16,118 validated episodes, multi-label
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster; IDE 13.2 against CLI 5.1 failures per 100 turns, CLI skewed to constraint violation (49.5 vs 32.3); medians of 3 and 5 turns differ

## History
- 2026-11-16 b42: created from the coding-agent misalignment study
- 2026-11-16 b42: CLI versus IDE split added from the same source
- 2026-11-17 b99: Sources line from the misalignment replication repo (symptoms)
- 2026-11-17 b99: Sources line from the misalignment replication repo (IDE against CLI)
