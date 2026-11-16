---
name: Label planted mutants by output difference on base and oracle inputs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Grade each mutant without assertions: compare its outputs with the reference on base and oracle inputs and label it invalid, rejected (base differs), success (only oracle differs) or undetected; subtlety is the share of oracle inputs that kill it.

## Sources
- notes/items/arxiv-org-abs-2609-35841.md: helpers/testing.py; a mutant throwing on any oracle input counts as invalid, which undercounts crash bugs

## History
- 2026-11-16 b27: created from the test-aware mutant generation paper
