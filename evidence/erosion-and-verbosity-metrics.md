---
name: Erosion and verbosity scores for code structure
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Erosion: give each function mass = cyclomatic complexity × √SLOC, and take the share of total mass in functions with complexity above 10. Verbosity: lines flagged by slop pattern rules or clone detection, over all lines.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench sections 2.3 and eq 4; clones are blocks of two or more statements, normalized and hashed; pattern rules are Python-only
- notes/items/gh-sprocketlab-slop-code-bench.md: scb-check code: erosion threshold is one constant (complexity 10); clones hash tree-sitter subtrees of two or more statements after renaming identifiers in order and replacing literals with type tokens; JavaScript verbosity is clone lines only
- notes/items/arxiv-org-abs-2603-24755.md: the paper section 2.3; mass code in src/slop_code/metrics/checkpoint/mass.py; each flagged line counted once
- notes/items/gh-godagoo-slopcheck-deslop.md: a TypeScript port (ts-morph); SLOC floored at 1; named callables only by default; the heaviest callables form the refactor worklist
- sources/repos/SprocketLab__slop-code-bench.md: also per-checkpoint churn, lines added plus removed over prior total
- sources/repos/gabeorlanski__scb-check.md: score.py
- sources/repos/godagoo__slopcheck-deslop.md: repo study: src/metrics.ts mass and erosion definitions

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
- 2026-11-16 b15: Sources line from the SlopCodeBench repo study
- 2026-11-16 b51: Sources line from the SlopCodeBench paper; statement unchanged
- 2026-11-16 b60: Sources line from slopcheck-deslop; statement unchanged
- 2026-11-17 f-b105: Sources line for the per-checkpoint churn ratio, moved from passing-code-still-erodes (verifier b105, log 15097)
- 2026-11-17 b126: Sources line added from the scb-check repo study
- 2026-11-17 b128: Sources line from the slopcheck repo study
