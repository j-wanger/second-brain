---
name: An erosion ratio can reward splitting code into many functions
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence-}
---
Quality-prompted arms wrote 30-46 callables against the control's 19-23, padding the ratio's denominator; the threshold ratio stayed 0 until one callable crossed complexity 10, then jumped to 0.60. Report raw counts beside the ratio.

## Sources
- notes/items/gh-godagoo-slopcheck-deslop.md: the note's reading of the experiment logs; it proposes max complexity or a count over 10 for small modules

## History
- 2026-11-16 b60: created from slopcheck-deslop; a limit on the structure measure, not on tracking structure
