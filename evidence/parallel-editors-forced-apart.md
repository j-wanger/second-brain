---
name: Force each parallel editor onto a different kind of change
status: dropped
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Run several editors in parallel, each told it must make one kind of change only, such as structural code or prompt guidance; evaluate every variant, adopt the best, and show the comparison next round.

## Sources
- sources/repos/china-qijizhifeng__agentic-harness-engineering.md: configs/base.yaml best_of_n, off by default with n 2; no results given (unmeasured)

## History
- 2026-11-17 b118: created from the AHE repo study
- 2026-11-17 f-b118: dropped (verifier b118: the AHE note line already holds this best-of-N design on many-comparisons-inflate-the-best as the case to avoid; keeping only the winner is not an archive)
