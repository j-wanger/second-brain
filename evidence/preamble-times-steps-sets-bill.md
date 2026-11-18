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
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: the data repo gives preambles of about 800 to 16,600 tokens, about a quarter of the per-step input gap; steps per run 88.1, 80.2 and 55.1, one harness auto-compacting in 8 of 45 runs; one model

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-16 b32: Sources line added, from HarnessTax
- 2026-11-16 b40: Sources line from TestDino's harness overhead benchmark
- 2026-11-17 b108: Sources line from the paper's data repo
- 2026-11-18 b151: Sources line from the harnesstax-replication repo study; statement unchanged
- 2026-11-18 f-b151: verifier b151 (log 20249): the harnesstax-github-io note line already holds that this config's cost tracked the tokens it added to the first call; rbartoli__harnesstax-replication line removed; statement unchanged
