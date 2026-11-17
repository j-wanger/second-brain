---
name: Each planted bug carries a witness test
kind: technique
attached_to:
  - {to: planted-ground-truth, as: technique}
---
Dedupe generated planted bugs by normalised text, then require each to carry a witness test that passes on both correct implementations and fails on the bug, proving it is not equivalent without human labelling.

## Sources
- notes/items/arxiv-org-abs-2406-09843.md: proposed by the note (unmeasured) in place of the paper's manual check, where two authors hand-checked 577 surviving mutants at about 13 hours each
- notes/items/arxiv-org-abs-2604-01518.md: a fixed planted set may hold equivalent mutants no test can kill; confirm each is killable before scoring (inferred)
- notes/items/gh-neu-se-llmorpheus.md: parse validity is not semantic difference; confirm each planted bug changes behaviour on some input (inferred)
- notes/items/gh-swe-bench-swe-smith.md: discarding bugs that break no test merges equivalent mutants with real test gaps (inferred)
- notes/items/arxiv-org-abs-2609-22220.md: a mutant counts only if some valid input kills it
- notes/items/engineering-fb-com-2025-09-30-security-llms-are-the-key-to-mutation-testing-and-.md: strip comments and drop lexical duplicates first

## History
- 2026-11-16 b16: created from the LLM-versus-rule mutation study
- 2026-11-16 b26: Sources line from PROBE; statement unchanged
- 2026-11-16 b28: Sources line added, from the LLMorpheus repo
- 2026-11-16 b28: Sources line added, from the SWE-smith repo
- 2026-11-16 b56: Sources line from the KernelBench checker study; statement unchanged
- 2026-11-16 b56: Sources line from Meta's mutation-testing post; statement unchanged
