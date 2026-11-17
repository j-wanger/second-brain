---
merged_into: betting-test-needs-more-wins
name: An anytime-valid test needs more wins than the exact test at tiny n
kind: finding
attached_to:
  - {to: sequential-test-trades-samples, as: evidence+}
---
The exact one-sided sign test rejects at 5 of 5 wins (p = 0.031), while betting wealth with clipped bets grows at most 1.5 per win and needs about 8 straight wins to reach 20.

## Sources
- notes/items/gh-gostevehoward-confseq.md: the note author's arithmetic from confseq's code defaults, not a run

## History
- 2026-11-17 b77: created from confseq
- 2026-11-17 m-b75: merged into betting-test-needs-more-wins (b76, the same 5-of-5 versus about 8 wins arithmetic)
