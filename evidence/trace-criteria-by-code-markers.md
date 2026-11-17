---
name: Trace criteria to tests by markers in the code
kind: technique
attached_to:
  - {to: durable-writes-run-by-the-harness, as: technique}
---
Link acceptance criteria to tests by code markers a checker reads, not trace records the agent must remember (the note's inference, unmeasured). In one build, a cooperative trace check caught a criterion with code but no test.

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build trace links are cooperative (the agent must call trace-update); Appendix D, one governed build

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
- 2026-11-17 f-b84: statement corrected (verifier b84, log 12808): the check that caught the untested criterion was the paper's cooperative trace (the agent calls trace-update), not a code-marker trace; the marker form is marked as the note's unmeasured inference
