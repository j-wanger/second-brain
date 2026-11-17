---
name: Rank a review brief by blast radius and reversibility
kind: technique
attached_to:
  - {to: review-only-the-anomalies, as: technique}
---
Render a deterministic review brief over the analysis result that ranks structural decisions by blast radius and reversibility, and cap it at about four.

## Sources
- notes/items/gh-fallow-rs-fallow.md: the decision surface in decision_surface.rs, which always exits 0 (unmeasured)

## History
- 2026-11-16 b57: created from fallow
