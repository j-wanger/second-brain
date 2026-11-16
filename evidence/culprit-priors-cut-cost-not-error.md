---
name: Culprit-search priors cut cost, not error
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
In a flake-aware culprit finder, build-graph and history priors cut cost but not error, and the information-gain stopping thresholds had no measurable effect.

## Sources
- notes/items/hackthology-com-flake-aware-culprit-finding-html.md: Sec. V variant comparison

## History
- 2026-11-16 b39: created from the flake-aware culprit finding paper
