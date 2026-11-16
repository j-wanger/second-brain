---
name: "A third or more of test-passing patches broke a reviewer's constraint"
kind: finding
attached_to:
  - {to: score-each-demand, as: evidence+}
---
Across four models on 303 instances, with the reviewer's constraint stated 221 of 644 test-passing patches broke it (34.3%); without it, 346 of 706 (49.0%).

## Sources
- notes/items/arxiv-org-abs-2609-04167.md: instances built to contain a separable trap, so the rate applies to trap-bearing tasks; Python only; one run per cell
- notes/items/arxiv-org-abs-2609-04167.md: without the constraint in the prompt, 346 of 706 test-passing patches broke it (49.0%)

## History
- 2026-11-16 b42: created from the review-constraint test paper
- 2026-11-16 b42: the unstated-constraint arm from the same source added
