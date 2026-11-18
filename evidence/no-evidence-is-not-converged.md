---
name: A refinement direction with no evidence never counts as converged
kind: technique
attached_to:
  - {to: flat-curve-is-not-convergence, as: technique}
---
Latch a refinement direction converged only when an iteration measures spec faults under 5% with its metric above 10%. A direction the iteration skipped is never counted converged, and mostly-error failures stop the whole task.

## Sources
- sources/repos/eth-sri__testsuitebench.md: iteration_convergence.py; a skipped direction left no summary, and reporting it would read as flawless; mutation score is not guarded by the metric floor

## History
- 2026-11-17 b124: created from the TestSuiteBench repo study
