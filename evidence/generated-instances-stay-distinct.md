---
name: "Generated eval instances must not copy their seed or each other"
kind: technique
attached_to:
  - {to: structured-synthetic-eval-inputs, as: technique}
---
When a model generates eval instances from a real seed, keep each new instance from copying the seed, earlier runs' outputs and the other instances made from it, so they are materially different rather than near-duplicates.

## Sources
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: source of the generator-sees-sanitized-seed technique; no separate instance

## History
- 2026-11-18 c: demoted from idea generated-instances-stay-distinct: 'keep each new instance from copying the seed... and the other instances' is a specific check on how synthetic eval inputs are built, a choice decided by 'Build synthetic eval inputs over dimensions chosen to target failures'.
