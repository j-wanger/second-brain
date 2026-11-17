---
name: Harnesses on one model spread ten points on Terminal-Bench
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
  - {to: cost-beside-accuracy, as: evidence+}
---
On Terminal-Bench 2 (89 tasks, claude-sonnet-4-6, one trial, 100-turn cap), harnesses on the same model scored 47.2% to 57.3%; the top one, with code mode, cost $206.43 against $70.30 for one at 52.8%.

## Sources
- sources/repos/aaif-goose__goose.md: evals/harbor/README.md snapshot of local runs; one trial per task, no intervals, cost missing for some runs

## History
- 2026-11-17 b109: created from the goose repo study
