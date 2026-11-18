---
name: Block-level traces beat line- and function-level traces
kind: finding
attached_to:
  - {to: self-correction-needs-external-signal, as: evidence+}
---
Trace granularity by basic block beat line and function granularity on accuracy, tokens and turns: 82.9 against 80.5 and 79.9.

## Sources
- notes/items/arxiv-org-abs-2402-16906.md: section 3.6
- notes/items/gh-floridsleeves-llmdebugger.md: Fig. 4; block level also used the fewest tokens, and function level needed about 8.1 iterations on average

## History
- 2026-11-16 b49: created from LDB
- 2026-11-16 b53: Sources line from the LDB repo
