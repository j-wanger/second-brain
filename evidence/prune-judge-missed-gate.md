---
name: A judge choosing old tool results to prune met no threshold
kind: finding
attached_to:
  - {to: deterministic-baseline-first, as: evidence+}
---
A judge rating whether old tool results were still needed scored AUC 0.71; no threshold dropped 30% with at most 10% misses (0.2 dropped 23.5%, missed 12.8%), and results of 12,000+ characters were needed in 10 of 12 cases.

## Sources
- sources/repos/DevMortimer__pi-warden.md: 200 sampled results, one judge; needed is a token-reuse proxy label

## History
- 2026-11-17 b91: created from the pi-warden repository
