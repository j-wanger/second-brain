---
name: Check the agent's structured result against forge state
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
The agent returns a strict schema result; code then checks its claims against outside state: the reported pull request must be open and close the issue, and its head must not change while feedback is collected.

## Sources
- sources/repos/owainlewis__machinist.md: agent.py raises when the PR is not open or the head moved; the docs say a structured result is a decision point, not proof (unmeasured)

## History
- 2026-11-18 b148: created from the Machinist repo study
