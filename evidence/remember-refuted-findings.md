---
name: "Remember refutations across reviews of the same change"
kind: technique
attached_to:
  - {to: enforce-advice-at-action-points, as: technique}
---
Keep a store of refutations across reviews of the same change: drop a finding an earlier review of it refuted, and record each refutation that landed.

## Sources
- sources/repos/saphan-ai__proven.md: Proven internal/pipeline/stores.go (H-MEM, on by default); its benefit is not measured

## History
- 2026-11-18 b154: created from the Proven repo study
