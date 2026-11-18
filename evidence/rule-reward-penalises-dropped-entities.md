---
name: Train query expansion on a rule-based reward that punishes dropped entities
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Score a query-expansion model's output with a rule-based reward, no model judge, that subtracts 30 when no keyword line keeps the query's named entities and 20 per entity missing from all output.

## Sources
- sources/repos/tobi__qmd.md: finetune/reward.py and finetune/README.md; called fast and deterministic, suitable as an RL signal (unmeasured)

## History
- 2026-11-18 b160: created from the qmd repo study
