---
name: Rank by a lower credible bound, not the mean
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Rank systems conservatively by mean plus a low quantile of their posterior spread, such as the 5% point, so a poorly measured system cannot rank high on a lucky mean.

## Sources
- notes/items/gh-mohsenhariri-scorio.md: scorio's eval_ranking.py ranks by mu + Phi^-1(q) * sigma, for example q = 0.05; the note would use it only as a tie-break the sign test leaves open (unmeasured)

## History
- 2026-11-17 b68: created from scorio; no technique covered ranking by a credible bound
