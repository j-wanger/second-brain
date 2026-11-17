---
name: Raising reasoning effort beat add-on harnesses on one model
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
With the model fixed on 100 tasks, raising effort from medium to xhigh gained +11.3 points at 3.5x cost; add-on harnesses gained +3.3 at 1.8x and +2.4 at 1.1x, and one at about 8x cost showed no clear improvement.

## Sources
- notes/items/surgehq-ai-blog-benchmarking-coding-agent-harnesses.md: Surge AI, sudo L7 tasks; deltas only, model-graded rubrics, no intervals or runs per task; the xhigh gain was largest on Verification and Thoroughness (+14.9) and Persistence (+9.8); equal-dollar comparison untested; the vendor sells evaluation

## History
- 2026-11-16 b54: created from Surge AI's harness benchmark
