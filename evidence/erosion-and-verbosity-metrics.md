---
name: Erosion and verbosity scores for code structure
kind: technique
attached_to:
  - {to: passing-code-still-erodes, as: technique}
---
Erosion: give each function mass = cyclomatic complexity × √SLOC, and take the share of total mass in functions with complexity above 10. Verbosity: lines flagged by slop pattern rules or clone detection, over all lines.

## Sources
- notes/items/earendil-com-posts-measuring-code-sloppiness.md: SlopCodeBench sections 2.3 and eq 4; clones are blocks of two or more statements, normalized and hashed; pattern rules are Python-only

## History
- 2026-11-16 b11: created from Measuring Code Sloppiness
