---
name: Trained phase-boundary compaction raised resolve; fixed-threshold compaction lowered it
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
On SWE-bench Verified one model went from 30.4% to 32.2% after fine-tuning to compact and 39.6% after RL; fixed compaction at 16K scored 28.8%, below the base.

## Sources
- notes/items/arxiv-org-abs-2610-02163.md: Table 1; RL also trained coding, so most of the gain is not isolated; one model, one scaffold, three runs, no intervals

## History
- 2026-11-16 b65: created from the AutoCompact paper
