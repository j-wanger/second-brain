---
name: "Keeping the cache across human think time would cut user-step tokens about half, at most"
kind: finding
attached_to:
  - {to: warm-cache-only-when-it-pays, as: evidence+}
---
Had user-started steps kept their prefix cache across human think time, their uncached tokens would fall 54.0% (2.70B) and priced cost 15.8% ($14,333); the authors state this as an upper bound, not an achievable policy.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/prefix_cache/human_idle_cache_counterfactual; counterfactual over priced rounds, 2026-07 prices

## History
- 2026-11-18 b162: created from the TraceLab repo study; sizes the most a cache kept through idle time could save
