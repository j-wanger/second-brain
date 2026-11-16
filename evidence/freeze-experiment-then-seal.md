---
name: Freeze the experiment at start and seal it before the test split
kind: technique
attached_to:
  - {to: preregister-runs-keep-failures, as: technique}
  - {to: holdout-matches-the-claim, as: technique}
---
Snapshot config, task lists, runtime sources and harness API at start and refuse any later change. Run the test split only after every round has a decision, then seal the best and refuse further decisions.

## Sources
- notes/items/gh-huangshengzebluesky-dsh-harness-evolution.md: freeze_experiment writes experiment.json; a change needs a new output folder; training-seal.json locks the best

## History
- 2026-11-16 b21: created from DSH harness evolution
