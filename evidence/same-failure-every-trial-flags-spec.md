---
name: The same failure in every trial points at the task
kind: technique
attached_to:
  - {to: report-repeat-success, as: technique}
---
When all trials fail the same test the same way, suspect insufficient instructions in the task, not the agent.

## Sources
- notes/items/arxiv-org-abs-2601-11868.md: Terminal-Bench 2.0 debug prompt (B.3) labels such failures as insufficient instructions
- notes/items/arxiv-org-abs-2610-10619.md: TestJack blames an underspecified prompt, and refutes no one, when more than half of the models' passing trials fail a requirement's witness (Appendix A.2)

## History
- 2026-11-16 b17: created from Terminal-Bench 2.0
- 2026-11-16 b27: Sources line from TestJack
