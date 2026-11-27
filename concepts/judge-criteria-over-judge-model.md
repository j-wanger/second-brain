---
name: A model judge's criteria can matter more than its model
aliases: [rubric quality over judge strength]
kind: principle
parent: independent-verifier
theme: verification
hubs:
  - {hub: unchecked-verdicts, role: primary}
relations:
  - {to: checker-sees-intent-not-code, type: overlaps, why: "shared: what the checker's author is given decides how strong the check is; differs: that idea is about grounding expectations in requirements and justified evidence rather than in the code alone, this one about specific criteria mattering more than the judge model"}
---
Applied to a model judge: in one study, criteria written by a strong model with the repository in view made judging more accurate and stable, while the judge model mattered little. Choose judge and criteria together by measured performance.

## Implementations
- notes/items/arxiv-org-abs-2601-04171.md: Agentic Rubrics: an agent reads the repository before the change and writes weighted, atomic rubric items; a cheap judge scores each 0 or 1 on the final diff
- notes/items/gh-withmartian-code-review-benchmark.md: the README says the top 5 review tools rank the same under three judge models (README claim, not checked)
- sources/repos/SprocketLab__slop-code-bench.md: each code-quality criterion is typed as verbosity or erosion and carries positive and negative indicator examples rendered into the judge prompt (unmeasured)

## History
- 2026-11-16 b50: created from Agentic Rubrics as a child of independent-verifier; no idea covered where a model judge's quality comes from
- 2026-11-16 f-b50: statement hedged to one study, 'atomic' dropped as a cause (verifier b50, log 7483)
- 2026-11-17 b72: refined with Martian's Code Review Bench; statement unchanged
- 2026-11-17 b105: refined with the SlopCodeBench repo study; statement unchanged
- 2026-11-17 b116: judge-model-flipped-one-verdict (evidence-) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b133: judge-swap-overturned-memory-verdict (evidence-) attached from the DreamBench-SWE repo study; statement unchanged
- 2026-11-18 f-b133: judge-swap-overturned-memory-verdict dropped; its rescore's family verdicts were not computable, so it showed no overturned verdict (verifier b133, log 18310); statement unchanged
- 2026-11-23 b177: distractor-clause-cleared-judge-errors (evidence+) attached from gbrain; statement unchanged
- 2026-11-26 verification closeout: statement replaced per the owner's walkthrough answer on verification/3 (sources/owner/2026-11-26-walkthrough-verification-3-check-forms.md); reviewer-accepted wording (review/verification-3-idea-rewordings-2026-11-26.md); unsigned, so a direct edit; display name changed to the reviewer-accepted name
- 2026-11-26 verification closeout: metadata aligned with the approved verification/2 (review/verification-2-metadata-2026-11-26.json): relation why (to checker-sees-intent-not-code)
