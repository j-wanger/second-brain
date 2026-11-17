---
name: Property-test crashes barely overlapped domain fuzzers' crashes
kind: finding
attached_to:
  - {to: union-of-checkers-catches-more, as: evidence+}
---
Against mature domain fuzzers, an agentic property-test writer reached 73-85% of the leader's coverage, beat both fuzzers on PyTorch, and its crashes overlapped almost none of the fuzzers' crashes.

## Sources
- notes/items/arxiv-org-abs-2610-34487.md: fuzzer comparison; compiler fuzzers and SQLancer covered more code

## History
- 2026-11-16 b56: created from the property-test writers study
