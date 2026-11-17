---
name: "A second judge pass rejects candidates by named categories"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
A second model pass judges only the quoted evidence of each extracted candidate and rejects it by named categories, including labels reflecting the judge's own taste and agent actions the log cannot show.

## Sources
- notes/items/arxiv-org-abs-2605-29442.md: eight reject categories in the validation prompt
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: replication package validation prompt; rejects style critiques with no developer pushback, and absent tool output or truncation markers read as failure

## History
- 2026-11-16 b42: created from the coding-agent misalignment study
- 2026-11-17 b99: Sources line from the misalignment replication repo
