---
name: Credit a repair against re-running the original action
kind: technique
attached_to:
  - {to: select-changes-with-the-deployed-agent, as: technique}
---
Net gain of a repair is the success rate with the alternative action minus the success rate when re-running the original action from the same point, since the original action sometimes succeeds on its own.

## Sources
- notes/items/arxiv-org-abs-2610-38610.md: Section 2; environments restorable by replaying an action prefix
- notes/items/arxiv-org-abs-2608-02464.md: repair hints credited only against a plain resample from the same rollback checkpoint

## History
- 2026-11-16 b11: created from Repairs for Whom
- 2026-11-16 b33: Sources line added from the agent failure detection paper
