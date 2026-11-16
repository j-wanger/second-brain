---
name: Admit a task's tests only if they separate full, empty and partial solutions
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Admit a task's tests only if the full reference solution passes, the empty workspace fails, and the solution with only its prerequisites still fails at least one test.

## Sources
- notes/items/arxiv-org-abs-2608-00267.md: LoopsBench Section 2.5; the released repo runs only the reference once, the three-trial check sits in the unreleased pipeline; Appendix D replaced a flaky timing assertion with a deterministic state check
- notes/items/gh-affaan-m-ecc.md: before any spend each hidden grader must score the reference 1 and the start workspace, a naive overlay and decoy overlays below 1

## History
- 2026-11-16 b13: created from LoopsBench
- 2026-11-16 b20: Sources line from ECC's GateGuard evaluation
