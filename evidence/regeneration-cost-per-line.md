---
name: Estimate code regeneration cost from tokens per line and a complexity-scaled retry factor
kind: technique
attached_to:
  - {to: cost-beside-accuracy, as: technique}
---
Estimate the model cost to regenerate a codebase per file: 10 output and 20 input tokens per line, input scaled by complexity density, times a retry-cycle factor rising with its square root, about 1.9 to 2.6 cycles.

## Sources
- sources/repos/boyter__scc.md: scc LOCOMO model in README.md and processor/locomo.go; unvalidated heuristic constants; prices regenerating known code, not creating it, and ignores context shared across files (stated limits)

## History
- 2026-11-17 b117: created from the scc repo study
- 2026-11-17 f-b117: the estimator's stated limits added to its Sources line, moved from a bound on cost-beside-accuracy (verifier b117); statement unchanged
