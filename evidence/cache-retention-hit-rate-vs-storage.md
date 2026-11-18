---
name: "Longer cache retention bought hit rate at a steep storage cost"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Replaying coding-agent traces, raising cache retention from 1 min to 1 h lifted the hit rate from 83.1% to 98.6% while stored cache grew from 0.79 to 5.21; 5 min already reached about 93.7%.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/prefix_cache/eviction_tradeoff; replay simulation over the merged trace, not a provider's real cache

## History
- 2026-11-18 b162: created from the TraceLab repo study; keeping a cache alive has a cost with diminishing returns
