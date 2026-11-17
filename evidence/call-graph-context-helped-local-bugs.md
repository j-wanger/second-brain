---
name: Caller and callee context helped a reviewer only on local bugs
kind: finding
attached_to:
  - {to: build-on-what-the-workspace-holds, as: evidence+}
---
Adding callers, callees and co-changed methods to the diff raised a model reviewer's exact bug finds from 26% to 32%; it helped when the fix stayed in touched methods (+14 points), not when it lay elsewhere.

## Sources
- notes/items/arxiv-org-abs-2611-06950.md: 98 bug commits, Sections 3 and 5.4; interval +1 to +12 points; 65% of bugs were missed by all four context slices

## History
- 2026-11-17 b82: created from the KG-AST budgeted CI and review paper (arXiv 2611.06950)
