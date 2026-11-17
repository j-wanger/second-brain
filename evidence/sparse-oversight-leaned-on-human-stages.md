---
name: A "sparse oversight" claim leaned on a human feeding staged specs
kind: finding
attached_to:
  - {to: count-feedback-rounds, as: evidence+}
---
Read in code, a multi-agent system described as decentralized with sparse oversight ran a synchronous loop in which a human picked a commit every 10 iterations and advanced 12 hand-written stage specs.

## Sources
- notes/items/arxiv-org-abs-2506-02049.md: EvoGit `evogit_algorithm.py` and `evogit_web_main.py`; qualitative, read from code

## History
- 2026-11-17 b76: created from EvoGit
