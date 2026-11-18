---
name: Build a clarification test by deleting facts from complete specs
kind: technique
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: technique}
---
Remove one to three facts from a complete problem statement; each removed fact becomes a key question with its ground-truth answer, and a judge returns the fact only when the agent asks a matching question.

## Sources
- notes/items/arxiv-org-abs-2607-00711.md: ClarifyCodeBench, 419 rows from LiveCodeBench v6; matching by a GPT-4o judge, majority of three; the repo's kappa 0.89 is unverified
- sources/repos/fangz-cs__ClarifyCodeBench.md: data/README.md, manual deletion-only editing with the solution unchanged, so the original hidden tests still grade the final code
- sources/repos/fangz-cs__ClarifyCodeBench.md: interact.py returns the annotated answer on a judged match, 'already answered' on a repeat and 'not relevant' otherwise, over at most 6 turns

## History
- 2026-11-16 b56: created from ClarifyCodeBench
- 2026-11-17 b125: two Sources lines added from the ClarifyCodeBench repo study
