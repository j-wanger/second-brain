---
name: Only the whole-rewrite memory collapsed, at constant size
kind: finding
attached_to:
  - {to: append-only-memory, as: evidence+}
---
Replaying an ALFWorld pool to N=600, only the whole-rewrite cheatsheet collapsed (20 to 10 to 9) at a constant 18.6K size, while append-style memories grew from 118K to 212K and 43KB to 100KB without collapsing.

## Sources
- sources/repos/DylanZSZ__Memory-Collapse-Eval.md: alfworld examine summary; gpt-5.4-mini, n=90 per cell, about 9 points Wilson noise; other arms are fresh builds

## History
- 2026-11-17 b92: created from the Memory-Collapse-Eval repo study
