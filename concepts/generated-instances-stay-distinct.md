---
name: Generated eval instances must not copy their seed or each other
aliases: [seed blacklist, clean instance generation]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
status: dropped
demoted_to: generated-instances-stay-distinct
---
When a model generates eval instances from a real seed, keep each new instance from copying the seed, earlier runs' outputs and the other instances made from it, so they are materially different rather than near-duplicates.

## Implementations
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: source of the generator-sees-sanitized-seed technique; no separate instance

## History
- 2026-11-17 f-b91: created (verifier b91, log 13550): the b91 store_gap said no idea covers keeping generated instances distinct, so the outcome is new, not attach to benchmark-contamination (answers memorised in training); generator-sees-sanitized-seed reattached here
- 2026-11-17 f-fix-b95: Implementations line reduced to a pointer (verifier fix-b95, log 14293): it restated source item 9, stored as the technique generator-sees-sanitized-seed; statement unchanged
- 2026-11-18 c: demoted to technique generated-instances-stay-distinct on structured-synthetic-eval-inputs: 'keep each new instance from copying the seed... and the other instances' is a specific check on how synthetic eval inputs are built, a choice decided by 'Build synthetic eval inputs over dimensions chosen to target failures'.
