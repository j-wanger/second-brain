---
name: Rule-only folding of repeated test logs cut their size
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Rule-only folding of test logs, with lossless back-references for byte-identical repeated runs, cut log size 40% on Jest, 6-9% on Vitest and 19.5% across 71 logs.

## Sources
- notes/items/gh-qybaihe-mu.md: src/admission/test-log.ts; the authors' numbers, not reproduced
- sources/repos/qybaihe__mu.md: README.md; 40.1% on Jest, 26.7% on pytest, 9.2% on open-source Vitest, 19.5% across 71 logs; measures what reaches the model, not task completion

## History
- 2026-11-16 b38: created from mu
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
