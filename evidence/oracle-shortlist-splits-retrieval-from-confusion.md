---
name: Oracle shortlist splits retrieval loss from confusion
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
To diagnose a selection failure, add an oracle arm whose shortlist always holds every valid option plus random distractors. Loss left there is confusion between options; the distance to the practical shortlist is the retrieval gap.

## Sources
- notes/items/arxiv-org-abs-2606-17519.md: section 4.1; random distractors are easier than real near-duplicates, so confusion is understated

## History
- 2026-11-17 b81: created from the enterprise tool-routing scaling paper
