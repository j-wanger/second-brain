---
name: Repeated sampling keeps raising the chance any sample is right
aliases: [coverage scaling, large language monkeys]
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
  - {to: coverage-then-selection, as: evidence+}
---
Coverage, the share of problems any sample solves, rose from 15.9% at k=1 to 56% at k=250 on SWE-bench Lite, and from 0.02% to 7.1% at 10,000 samples on CodeContests with Gemma-2B; it grows roughly as exp(a·k^b).

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al.; oracle coverage, judged by the full hidden test set, not a deployable picker

## History
- 2026-11-16 b16: created from Large Language Monkeys
- 2026-11-16 b55: attached evidence+ to coverage-then-selection (new idea, S*): it measures coverage with an oracle picker
