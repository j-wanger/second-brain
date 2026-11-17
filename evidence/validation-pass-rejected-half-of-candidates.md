---
name: "A quote-checking pass rejected nearly half of model-extracted failures"
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence+}
---
A validation pass judging only quoted evidence kept 16,118 of 29,896 model-extracted failure candidates (53.9%); the extracting judge's own priors caused 42.28% of the rejects.

## Sources
- notes/items/arxiv-org-abs-2605-29442.md: one model, one codebook; human-checked extraction precision afterwards 0.93
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: repo poster; 29,896 candidates, 16,118 kept (53.9%), rejects 42.3% normative prior bias and 57.7% observational blind spots; all stages GPT-5.4

## History
- 2026-11-16 b42: created from the coding-agent misalignment study
- 2026-11-17 b99: Sources line from the misalignment replication repo
