---
name: Error grep blew up noisy logs past the model's budget
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
Where error and failed markers sat in test-progress noise, grep turned a 31k-line log into 161k tokens and a 10k-line log into 359k tokens, and two models abstained; a bounded tail survived.

## Sources
- sources/repos/eyuansu62__LogDx.md: technical report, density-driven inflation; two named cases; the 120k fallback threshold was tuned on the same 35 cases

## History
- 2026-11-17 b124: created from the LogDx repo study
