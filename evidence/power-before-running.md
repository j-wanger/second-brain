---
name: Size the eval before running it
aliases: [power analysis, minimum detectable effect, choose repeat count]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
From one pilot run with many repeats, split variance into spread across items and per-item sampling noise. Pick repeats until noise is small beside item spread, then compute the smallest detectable gap; skip comparisons that cannot reach it.

## Sources
- notes/items/arxiv-org-abs-2411-00640.md: Sections 3 and 5; repeats 1 to 10 at n=198 cut the detectable gap from 13.2% to 7.5%; lowering temperature is not a substitute
- notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: a 3-point gap at 80% power needs about 969 questions; K=4 repeats halve the variance with a two-thirds ceiling; never pool repeats as independent
- notes/items/arxiv-org-abs-2608-13867.md: Ch 1.2: smallest decision-changing effect, pilot variance, solve for task and run counts; no verdict if the design cannot resolve it
- notes/items/gh-rohithreddybc-agentstats.md: runs_needed; MDE as a design property only, never a post-hoc verdict
- notes/items/arxiv-org-abs-2103-03098.md: Noether's formula: 29 pairs at gamma 0.75; P(A > B) below 0.6 needs over 500
- sources/repos/ASSERT-KTH__vestige.md: power_analysis.py

## History
- 2026-11-16 b4: created from Adding Error Bars to Evals
- 2026-11-16 b15: Sources line from Anthropic's statistical-evals post
- 2026-11-16 b18: Sources line from Engineering Reliable Coding Agents; statement unchanged
- 2026-11-16 b23: Sources line from agentstats; statement unchanged
- 2026-11-16 b25: Sources line from Accounting for Variance in ML Benchmarks
- 2026-11-16 m-b23: trimmed after merging parallel lanes; 0 lines counted; three Sources lines shortened
- 2026-11-17 b86: Sources line from the vestige repo
- 2026-11-18 b153: Sources line from the agentstats repo study; statement unchanged
- 2026-11-18 f-b153: verifier b153 (log 20369): a second study of one repository is not a second source (verifier precedent, f-b144); runs_needed is already cited; rohithreddybc__agentstats line removed; statement unchanged
