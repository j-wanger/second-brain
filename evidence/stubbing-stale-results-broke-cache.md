---
name: Stubbing stale tool results saved nothing or lost to cache rewrites
kind: finding
attached_to:
  - {to: stable-prefix-for-cache, as: evidence+}
---
In offline replay, stubbing stale tool results only at cache-cold points saved 0.00% in the median session (10 of 1,042 sessions had such a point); stubbing at every call lost up to 37.1% to cache rewrites.

## Sources
- sources/repos/DevMortimer__pi-warden.md: one machine; tokens estimated as characters / 4; costing leans against the feature

## History
- 2026-11-17 b91: created from the pi-warden repository
