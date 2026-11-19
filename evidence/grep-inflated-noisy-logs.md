---
name: Error grep blew up noisy logs past the model's budget
kind: finding
attached_to:
  - {to: budget-gated-reducer-router, as: evidence+}
---
Where error and failed markers sat in test-progress noise, grep turned a 31k-line log into 161k tokens and a 10k-line log into 359k tokens, and two models abstained; a bounded tail survived.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report, density-driven inflation; two named cases; the 120k fallback threshold was tuned on the same 35 cases

## History
- 2026-11-17 b124: created from the LogDx repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to budget-gated-reducer-router (consolidation): grep output of unknown size blew the budget where a bounded tail survived, which is what that technique's budget gate guards; a reducer finding, not one tool's interface
