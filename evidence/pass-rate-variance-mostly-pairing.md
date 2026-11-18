---
name: Pass rate varied most with the model-scaffold pairing
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
Across 21 agent and model cells on Terminal-Bench, the model-scaffold interaction was the largest share of pass-rate variance (40%, model 31%, scaffold 29%); failure tail length was driven by the model (44%) more than the scaffold (8%).

## Sources
- sources/repos/xz-Sean__cli_trajectory_analysis.md: results/findings_RQ123.md variance decomposition; bootstrap intervals are wide (interaction 0.22-0.69)
- conflicts with: ability-adds-model-and-scaffold

## History
- 2026-11-18 b164: created from the Failure as a Process replication package
