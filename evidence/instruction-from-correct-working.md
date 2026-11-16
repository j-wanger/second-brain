---
name: Reverse-engineer an instruction from a correct worked solution
kind: technique
attached_to:
  - {to: induce-routines-from-successes, as: technique}
---
Take a correct worked-out solution and have the model write the instruction that would produce it; use that as a new candidate prompt.

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder Lamarckian operator; lowest yield (6.3%) on GSM8K, said to matter most when the problem description is vague

## History
- 2026-11-16 b29: created from Promptbreeder
