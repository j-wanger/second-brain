---
name: A renderer blanked the judge's input while hashes and checkers passed
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A trajectory renderer dropped every structured tool call, so 53 of 60 judged steps looked blank to the judge, yet every packet matched its recorded hash and both checkers passed.

## Sources
- notes/items/arxiv-org-abs-2611-02676.md: one pipeline, 30 trajectories

## History
- 2026-11-16 b19: created from the judge input-assurance paper
