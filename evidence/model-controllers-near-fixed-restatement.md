---
name: "Model controllers barely beat a fixed goal restatement at far higher cost"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
On 80 full coding tasks by 3 runs, strict success was 27.50% with no controller, 31.25% with a fixed goal restatement ($9.47), and 36.25% for the best model controller ($34.68); one model controller fell to 24.17%.

## Sources
- notes/items/arxiv-org-abs-2608-28281.md: no significance tests; the top four controllers differ by at most 6 of 240 runs
- notes/items/arxiv-org-abs-2608-28281.md: best model controller 36.25% at $34.68 a run; one fell to 24.17%, below no control

## History
- 2026-11-16 b42: created from the runtime-controller benchmark
- 2026-11-16 b42: controller results from the same source added
