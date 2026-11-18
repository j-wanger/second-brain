---
name: Label planted mutants by output difference on base and oracle inputs
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Grade each mutant without assertions: compare its outputs with the reference on base and oracle inputs and label it invalid, rejected (base differs), success (only oracle differs) or undetected; subtlety is the share of oracle inputs that kill it.

## Sources
- notes/items/arxiv-org-abs-2609-35841.md: helpers/testing.py; a mutant throwing on any oracle input counts as invalid, which undercounts crash bugs
- sources/repos/codingWhale13__test-aware-mutants.md: the repo's status code: rejected if base outputs differ, success if only extended-test outputs differ, else undetected

## History
- 2026-11-16 b27: created from the test-aware mutant generation paper
- 2026-11-17 b119: Sources line from the test-aware-mutants repo study; statement unchanged
