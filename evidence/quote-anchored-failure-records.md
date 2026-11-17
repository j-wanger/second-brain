---
name: "Extract a failure only with a quoted turn, precision over recall"
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
When mining session logs for agent failures, have the extractor emit a record only with a turn-anchored verbatim quote, favouring precision over recall.

## Sources
- notes/items/arxiv-org-abs-2605-29442.md: extraction pass over 20,574 sessions; every record needs a turn-anchored quote
- sources/repos/ND-SaNDwichLAB__coding-agent-misalignment.md: replication package extraction prompt; precision over recall, record only what is observable, else an empty array

## History
- 2026-11-16 b42: created from the coding-agent misalignment study
- 2026-11-17 b99: Sources line from the misalignment replication repo
