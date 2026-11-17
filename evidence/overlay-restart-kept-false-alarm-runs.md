---
name: An overlay restart lost far fewer wrongly stopped runs than a cold restart
kind: finding
attached_to:
  - {to: spend-before-the-run, as: evidence+}
---
Of runs stopped by a false alarm (runs that would have passed), a cold restart lost 27.5% and a restart offering the stopped run's edits as an overlay lost 8.8%.

## Sources
- notes/items/arxiv-org-abs-2608-03222.md: Fail-Fast, Restart-Smart; one scaffold (mini-swe-agent), one benchmark, 100 instances x 5 seeds, exact McNemar on paired trajectories

## History
- 2026-11-16 b51: created from Fail-Fast, Restart-Smart
