---
name: A judge shown each review comment with its diff hunk agreed closely with humans
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
A model labelling bot review comments, shown each comment beside its diff hunk, agreed with two human labellers on 200 comments at kappa 0.86-1.0, and alpha 0.87-0.95 on scores.

## Sources
- notes/items/arxiv-org-abs-2604-24450.md: section 3.3; GPT-5.1; 200-comment validation sample, a third human settling disagreements

## History
- 2026-11-17 b84: created from the reviewer-bot feedback study
