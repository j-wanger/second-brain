---
name: Trace criteria to tests by markers in the code
kind: technique
attached_to:
  - {to: durable-writes-run-by-the-harness, as: technique}
---
Link acceptance criteria to tests by code markers a checker reads, not trace records the agent must remember (the note's inference, unmeasured).

## Sources
- notes/items/arxiv-org-abs-2606-26924.md: Rel(AI)Build trace links are cooperative (the agent must call trace-update); in Appendix D's one governed build that cooperative trace check caught a criterion with code but no test

## History
- 2026-11-17 b84: created from the Rel(AI)Build control plane paper
- 2026-11-17 f-b84: statement corrected (verifier b84, log 12808): the check that caught the untested criterion was the paper's cooperative trace (the agent calls trace-update), not a code-marker trace; the marker form is marked as the note's unmeasured inference
- 2026-11-17 f-fix-b87: verifier fix-b87 (log 13469): statement kept to the method, marked the note's inference; the Appendix D catch, made by the cooperative trace this technique argues against, moved to the Sources line as context
