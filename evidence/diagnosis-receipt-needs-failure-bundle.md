---
name: An optimizer's diagnosis counts only after it reads the failure bundle
kind: technique
attached_to:
  - {to: grade-by-world-evidence, as: technique}
---
Count a run as diagnosed by an optimizing agent only after it reads a reconstructed failure bundle, not when it opens the trajectory's first page; a failed evidence gate returns the next tool call to make.

## Sources
- sources/repos/rsi-gear__gear.md: trajectory-reconstruction implementation plan; opening offset 0 had been counted as a diagnosis; a plan, unmeasured

## History
- 2026-11-18 b153: created from the Gear repo study
