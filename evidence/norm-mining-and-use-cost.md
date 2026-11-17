---
name: Mining and using a rule package cost far more than it gained
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
Mining repository norms cost about 9.6M input tokens and 9 minutes per snapshot, and coding with the delivered package cost 34% more tokens and 25% more time.

## Sources
- notes/items/arxiv-org-abs-2610-07757.md: RepoNorm; set against a 7.4 to 10.8% relative compliance gain
- sources/repos/SYSUSELab__RepoNorm.md: expected.json: mining a mean 9.18 minutes per snapshot, 3.2% of the coding hours; every package ended partial

## History
- 2026-11-16 b33: created from RepoNorm
- 2026-11-17 b104: Sources line from the RepoNorm repo study
