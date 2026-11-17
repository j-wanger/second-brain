---
name: A trace-annotating judge agreed only 84.9% within tolerance
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
An LLM judge annotating coding-agent traces reached only 84.9% agreement within tolerance, lower across judge models, while deterministic tool counts carried most of the signal.

## Sources
- notes/items/arxiv-org-abs-2608-01347.md: Sections 4-5 annotation of 2,801 traces; the note's reading of where the signal sits

## History
- 2026-11-16 b59: created from the prompt-induced waste benchmark
