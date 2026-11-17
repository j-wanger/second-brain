---
name: Grade each step on every earlier step's hidden tests
kind: technique
attached_to:
  - {to: score-final-state, as: technique}
---
After each request, pass only git history into a fresh verifier container that runs the hidden tests of all requests so far; the hidden tests never enter the agent's container.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: grader/carry_forward_step_grader.py

## History
- 2026-11-16 b52: created from BOBA
