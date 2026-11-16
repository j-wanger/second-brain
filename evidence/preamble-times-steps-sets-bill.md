---
name: Harness cost was the first call's size times the step count
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
  - {to: record-harness-version, as: evidence+}
---
Harness cost differed up to 3x per task under one model: the bill is first-call size times step count, plus per-step growth. Preambles were 16,581, 7,025 and 829 tokens, while tool returns per call were about equal.

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: sec. 4.4, App. G
- notes/items/harnesstax-github-io.md: a personal config's cost tracked the tokens it added to the first call, 9.9k on a 1.3k base
- notes/items/testdino-com-blog-harness-overhead-benchmark.md: the post reads the same paper: cost per task up to 3x while pass rates stay within 5 points on 447 tasks; about a quarter of the per-step gap is the preamble

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-16 b32: Sources line added, from HarnessTax
- 2026-11-16 b40: Sources line from TestDino's harness overhead benchmark
