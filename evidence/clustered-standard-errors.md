---
name: Cluster the error bars on what items share
aliases: [clustered SE, correlated questions]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
When items come in groups that pass or fail together (one passage, one run, one module), compute the standard error over clusters, not items. On real eval data the clustered error was 1.1x to 3.05x the naive one.

## Sources
- notes/items/arxiv-org-abs-2411-00640.md: Adding Error Bars to Evals, Section 2.2 and Table 4; adds within-cluster cross terms to the variance
- notes/items/anthropic-com-research-statistical-approach-to-model-evals.md: the post's summary of the same paper: on DROP the clustered error was 1.34 against a naive 0.44; with only a few clusters the note proposes a paired test per cluster with the direction agreeing across clusters instead (inferred)
- notes/items/arxiv-org-abs-2503-01747.md: the note treats items from one module as a cluster, or reports per module, so a few modules do not read as many independent trials (inferred); the paper finds clustered errors under-cover at small N
- notes/items/arxiv-org-abs-2607-12161.md: a task-clustered bootstrap resamples tasks, not runs
- notes/items/arxiv-org-abs-2604-04978.md: prompt-clustered bootstrap

## History
- 2026-11-16 b4: created from Adding Error Bars to Evals
- 2026-11-16 b15: Sources line from Anthropic's statistical-evals post
- 2026-11-16 b16: Sources line from Bowyer et al. on small-eval error bars; statement unchanged
- 2026-11-16 b18: Sources line from Token Reduction Is Not Cost Reduction; statement unchanged
- 2026-11-16 b42: source added from the permission-gate stress test
