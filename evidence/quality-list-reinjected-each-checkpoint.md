---
name: A quality list re-sent at every checkpoint ended with less erosion
kind: finding
attached_to:
  - {to: memory-timing-schedule, as: evidence+}
  - {to: passing-code-still-erodes, as: evidence+}
---
Mean erosion at checkpoint 8: control 0.298, quality prompt at start only 0.249, gotcha list every checkpoint 0.083, full prompt every checkpoint 0.074. With 3 runs per arm, a sign test cannot separate the arms.

## Sources
- notes/items/gh-godagoo-slopcheck-deslop.md: one model, one TypeScript app, eight cumulative specs; the note checked the JSONL logs against the README; the cheap list carried most of the effect

## History
- 2026-11-16 b60: created from slopcheck-deslop; exposure at each checkpoint, not at start, moved the level
