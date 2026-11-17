---
name: Trace criteria to tests by markers in the code
kind: technique
attached_to:
  - {to: durable-writes-run-by-the-harness, as: technique}
---
Link acceptance criteria to tests with markers in the code that a checker reads, not with trace records the agent must remember to write; such a trace check caught a criterion with code but no test.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build trace links are cooperative (the agent must call trace-update); Appendix D, one governed build

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
