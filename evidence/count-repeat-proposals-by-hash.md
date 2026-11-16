---
name: Hash normalised proposal text to count repeats
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Hash each normalised proposal and count repeat proposals per generation; frequent repeats mean the proposer is stuck.

## Sources
- notes/items/arxiv-org-abs-2611-02797.md: the note's adaptation of the paper's new, revision and duplicate labels; one method repeated itself in 67.6% of its proposals on one game (Sec. 4.2)

## History
- 2026-11-16 b19: created from SelfImprove-Bench
- 2026-11-16 f-b19: Sources line extended with the observed repeat rate, folded in from improver-repeated-own-proposals (verifier b19: a stuck proposer, without claiming archive variety prevents it)
