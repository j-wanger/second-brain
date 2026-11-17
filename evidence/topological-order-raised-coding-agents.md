---
name: A callee-first build order raised two coding agents
kind: finding
attached_to:
  - {to: refine-callees-before-callers, as: evidence+}
---
Giving Cursor and Claude Code a callee-first topological build order gained 6 to 10 points of entity solve rate on DevEval+.

## Sources
- notes/items/arxiv-org-abs-2610-15708.md: Table 1 (+Topo rows); 20 Python modules, 247 entities; benchmark revised by the same authors
- conflicts with: own-earlier-code-order-hurt

## History
- 2026-11-16 b56: created from SpecForge
