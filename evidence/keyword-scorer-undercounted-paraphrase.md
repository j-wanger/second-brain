---
name: "A keyword scorer undercounted what paraphrased summaries carried"
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A keyword scorer requiring a literal host string undercounted compaction laundering because summaries paraphrase; an LLM judge's verdicts agreed 18/18 with a different model family's on a stratified sample of 2 summaries per harness.

## Sources
- sources/repos/pixee__flat-compaction-attacks-oct-2027.md: judge_validation.md; the judge shares a family with the summarizers, which is why the cross-family check was run; small sample

## History
- 2026-11-18 b149: created from the flat-compaction-attacks repo study
