---
name: Grade each step on every earlier step's hidden tests
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
After each request, pass only git history into a fresh verifier container that runs the hidden tests of all requests so far; the hidden tests never enter the agent's container.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: grader/carry_forward_step_grader.py
- sources/repos/amazon-agi__BOBA-bench.md: harness README and GRADER.md; only committed git history reaches the fresh verifier container

## History
- 2026-11-16 b52: created from BOBA
- 2026-11-17 b113: Sources line from the BOBA-bench repository; statement unchanged
