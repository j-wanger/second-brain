---
name: Admit a generated bug only through execution gates
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Before a generated bug is used: a minimum number of tests pass on the original, the bug touches a minimum number of files, a minimum number of previously passing tests fail after injection, and weakening makes some pass again.

## Sources
- notes/items/arxiv-org-abs-2512-18552.md: Self-Play SWE-RL consistency checks, Sec. 2.3, Fig. 4

## History
- 2026-11-16 b26: created from Self-Play SWE-RL
