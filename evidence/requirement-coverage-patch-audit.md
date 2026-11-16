---
name: Audit a patch against the prompt split into atomic requirements
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Split the prompt into atomic requirements, mark which the tests cover and which the patch implements, then inspect the diff for untested code and reward hacks: hard-coded values, special cases, environment sniffing, harness tampering, stubs.

## Sources
- notes/items/arxiv-org-abs-2610-10619.md: Section 3.2 per-trial audit, prioritized by mutation testing; run by an LLM audit agent

## History
- 2026-11-16 b27: created from TestJack
