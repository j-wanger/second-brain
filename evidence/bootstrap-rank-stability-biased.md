---
name: Bootstrap-versus-full-data rank stability reads high for identical systems
kind: finding
attached_to:
  - {to: split-half-rank-agreement, as: evidence+}
---
The common check that compares rankings on bootstrap samples with the full-data ranking is biased upward: identical systems score a Kendall tau of about 0.5, not 0.

## Sources
- notes/items/gh-rohithreddybc-agentstats.md: documented by the agentstats authors in ranking.py; its accompanying paper is unpublished and the claim was not rerun

## History
- 2026-11-16 b23: created from agentstats
- 2026-11-19 b169: moved from check-the-scoring-instrument to small-gaps-need-intervals (consolidation): a common rank-stability check overstates stability: bears on how spread is reported
- 2026-11-19 f-b169: verifier b169 (log 22772): unclear settled by reading the agentstats note: the finding bears only on which rank-stability check to use (bootstrap-vs-full-data gives tau near 0.5 for identical systems), a method bias, not silent scoring code; moved from small-gaps-need-intervals to the technique split-half-rank-agreement (evidence+)
