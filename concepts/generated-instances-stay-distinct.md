---
name: Generated eval instances must not copy their seed or each other
aliases: [seed blacklist, clean instance generation]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
---
When a model generates eval instances from a real seed, keep each new instance from copying the seed, earlier runs' outputs and the other instances made from it, so they are materially different rather than near-duplicates.

## Implementations
- sources/repos/DeepSoftwareAnalytics__SWE-Gate.md: the generator gets a sanitized seed summary and a blacklist of earlier instances, is told not to open prior run outputs, and each new instance must differ from every blacklist entry and every other one (unmeasured)

## History
- 2026-11-17 f-b91: created (verifier b91, log 13550): the b91 store_gap said no idea covers keeping generated instances distinct, so the outcome is new, not attach to benchmark-contamination (answers memorised in training); generator-sees-sanitized-seed reattached here
