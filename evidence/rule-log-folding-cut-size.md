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
- 2026-11-18 b151: Sources line from the mu repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20159): the gh-qybaihe-mu note line already cites src/admission/test-log.ts and the authors' folding numbers; qybaihe__mu line removed; statement unchanged
