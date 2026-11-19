---
name: Indexing and summarizing tool output cut context bytes 96%
kind: finding
attached_to:
  - {to: reduce-bulky-input-before-the-model-reads-it, as: evidence+}
---
On 21 scenarios over captured tool output, 376 KB of raw output became 16.5 KB in context (96%): summarizing scenarios saved 98% and exact-chunk search 82%. Task success was not measured.

## Sources
- sources/repos/mksglu__context-mode.md: BENCHMARK.md; bytes only; the doc calls one summarized page useless for coding

## History
- 2026-11-18 b142: created from the context-mode repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to reduce-bulky-input-before-the-model-reads-it (consolidation): member of the new idea reduce-bulky-input-before-the-model-reads-it
