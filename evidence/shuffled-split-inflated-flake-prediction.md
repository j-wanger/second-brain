---
name: A shuffled split inflated flakiness prediction over a time split
kind: finding
attached_to:
  - {to: holdout-matches-the-claim, as: evidence+}
---
Test-level flakiness prediction scored MCC 0.77 on a shuffled split and 0.52 on a time split.

## Sources
- notes/items/conf-researchr-org-details-ase-2024-ase-2024-industry-showcase-5-the-importance-.md: Section 8.1; one dataset
- notes/items/arxiv-org-abs-2302-10594.md: arXiv version, Section 5.2: time split of 8,000 then 2,000 builds; a shuffled split 'greatly' overestimates (no number in this version)

## History
- 2026-11-16 b20: created from the Chromium execution-failure flakiness paper
- 2026-11-16 b65: Sources line from the arXiv version of the Chromium study
