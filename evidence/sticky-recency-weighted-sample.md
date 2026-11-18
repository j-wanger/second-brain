---
name: Sample transcripts by recency with a sticky per-transcript draw
kind: technique
attached_to:
  - {to: error-analysis-before-evaluators, as: technique}
---
When there are too many transcripts to analyze, sample up to 100, weighting each by recency (halving every 14 days) with a 20% floor per session category, and derive each draw from the transcript's identity so reruns reuse cached analyses.

## Sources
- sources/repos/kunchenguid__backpass.md: README and src/sample.js (unmeasured)

## History
- 2026-11-18 b136: created from the backpass repo study
