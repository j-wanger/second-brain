---
name: Rule-only folding of repeated test logs cut their size
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Rule-only folding of test logs, with lossless back-references for byte-identical repeated runs, cut log size 40% on Jest, 6-9% on Vitest and 19.5% across 71 logs.

## Sources
- notes/items/gh-qybaihe-mu.md: src/admission/test-log.ts; the authors' numbers, not reproduced

## History
- 2026-11-16 b38: created from mu
