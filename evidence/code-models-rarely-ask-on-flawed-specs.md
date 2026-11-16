---
name: Code models mostly wrote code anyway on flawed specs
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
On specs hand-edited to be ambiguous, inconsistent or incomplete, over 60% of model responses wrote code anyway; three models asked under 20% of the time, and Pass@1 fell 35% to 52% against the original problems.

## Sources
- notes/items/arxiv-org-abs-2406-00215.md: 762 problems from 164 HumanEval problems; asking measured by a regex for no code block

## History
- 2026-11-16 b41: created from the HumanEvalComm paper
