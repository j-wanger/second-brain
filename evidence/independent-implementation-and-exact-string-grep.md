---
name: Run hidden tests on a second correct implementation and grep for unstated exact strings
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Run each hidden test against a second, independently written correct implementation, and grep hidden tests for exact-string assertions on messages the task brief never states, to catch over-specified tests without a model.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: proposed by the note author as a cheap deterministic guard beside the paper's LLM labeller; unmeasured (inferred)

## History
- 2026-11-17 f-b75: created (verifier b75, log 11579): the ExLabel note's guard, moved off second-implementation-differs-on-purpose, which prescribes differing on purpose
