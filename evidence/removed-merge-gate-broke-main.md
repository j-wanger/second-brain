---
name: Dropping the merge gate at hundreds of agents let broken commits land
kind: finding
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: evidence+}
---
Removing a central merge and quality gate at hundreds of workers meant accepting a small, steady error rate and still needing a final green pass; public reports then said main CI was red and recent commits did not compile.

## Sources
- notes/items/cursor-com-blog-self-driving-codebases.md: the author disputed the severity and said it was fixed; applies at hundreds of workers
- notes/items/cursor-com-blog-scaling-agents.md: the integrator became one gate for hundreds of workers and was removed; requiring every commit green serialized the system, so a small error rate plus a green-branch fixup pass was accepted

## History
- 2026-11-16 b34: created from the self-driving codebases post
- 2026-11-16 b43: Sources line from Cursor's scaling-agents post; statement unchanged
