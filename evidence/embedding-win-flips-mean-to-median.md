---
name: An embedding comparison's winner flipped from mean to median error
kind: finding
attached_to:
  - {to: report-the-tail-beside-the-median, as: evidence+}
---
Pooled trajectory embeddings beat time-series embeddings in 31 of 40 cells by mean RMSE but in only 17 of 40 by median RMSE, so the reported claim that they match or outperform in most configurations holds only by the mean.

## Sources
- sources/repos/SAILResearch__swe-agent-subset-selection.md: the replication package's check of the paper's section 7.2 claim; one embedding model

## History
- 2026-11-17 b103: created from the subset-selection replication package
