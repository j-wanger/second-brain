---
name: Regenerate generated output to grade how a change was made
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Grade process, not only outcome: regenerate the generated file from the edited source and diff it, so an agent that hand-edited the generated output is told apart from one that edited the source.

## Sources
- notes/items/gh-antoga-agents-contract.md: bench/ab_test.py, one of five deterministic criteria
- sources/repos/AntoGA__agents-contract.md: bench/ab_test.py scores generated_in_sync as the source edited and the current file equal to a fresh regeneration

## History
- 2026-11-17 b73: created from the agents-contract repo study
- 2026-11-17 b88: Sources line from the repo itself; statement unchanged
