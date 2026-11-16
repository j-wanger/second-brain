---
name: "Deterministic metadata filters skip a repair agent on hopeless cases"
kind: technique
attached_to:
  - {to: deterministic-baseline-first, as: technique}
---
Before running a repair agent, abstain by metadata rules: build failure, test already failing at head, known flaky (pass and fail at one version), tool-made change, change already edited, oversize changes. These dropped 69.55% of 2,567,829 failures.

## Sources
- notes/items/arxiv-org-abs-2610-07289.md: no per-filter breakdown

## History
- 2026-11-16 b42: created from the low-latency test-repair agent paper
