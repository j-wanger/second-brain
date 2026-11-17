---
name: Dropping outcome strata hurt, repo strata did nothing
kind: finding
attached_to:
  - {to: subset-stratified-by-past-outcome, as: evidence+}
---
Removing the past-pass-count grouping cost +31 to 37% RMSE; stratifying by repository did nothing, and crossing repository with outcome made the estimate worse.

## Sources
- notes/items/arxiv-org-abs-2609-24928.md: ablation over the paper's result tables; shortlisting by geometry then drawing at random cost +21 to 26%
- sources/repos/SAILResearch__swe-agent-subset-selection.md: replication package: repository strata gained under 2% on two datasets and swung -17.3% to +7.9% on the third; crossing with outcome made multi-model 5% RMSE 11% worse; clustering in place of outcome cost 9-16%

## History
- 2026-11-17 b77: created from the subset selection paper
- 2026-11-17 b103: Sources line from the subset-selection replication package
