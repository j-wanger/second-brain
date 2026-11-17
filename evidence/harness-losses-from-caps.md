---
name: The harness effects above noise came from a cap, not the loop
kind: finding
attached_to:
  - {to: record-harness-version, as: evidence+}
---
On 447 tasks, two harnesses were equivalent within 5 points; the only effects above noise were a third harness's losses, half from a 32k output cap with no resume prompt.

## Sources
- notes/items/arxiv-org-abs-2610-04433.md: sec. 4.3, App. H; transplanting a resume prompt was not significant (6 better, 2 worse, p = .29) and cost 1.23x steps
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: the data repo restates the losses, 9.2 and 7.9 points on 447 tasks with one local model, half the gap on one model in runs its output cap cut short

## History
- 2026-11-16 b18: created from What Does a Harness Buy?
- 2026-11-17 b108: Sources line from the paper's data repo
