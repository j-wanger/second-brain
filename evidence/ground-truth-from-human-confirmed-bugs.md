---
name: Build review ground truth from human-confirmed bugs
kind: technique
attached_to:
  - {to: label-independent-of-compared-systems, as: technique}
---
Take review ground truth from bugs humans confirmed: those flagged in review before merge, and those a later fix PR traces back to the inducing PR with git blame; score findings against them, not similarity to human comments.

## Sources
- notes/items/arxiv-org-abs-2610-13668.md: Section 3; 37 of 40 sampled bugs were valid; findings matched by a three-model LLM panel; precision not measured

## History
- 2026-11-16 b65: created from the code review agent bug-detection benchmark
