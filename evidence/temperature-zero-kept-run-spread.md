---
name: Temperature 0 did not steady coding-agent runs, which split early
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Temperature 0 never reduced run-to-run spread and once raised it (0.7 at T=0.6, 1.2 at T=0). Repeated runs first differed at median token 5 to 9, or 32 to 56 at T=0, within the first 1% of the trajectory.

## Sources
- notes/items/arxiv-org-abs-2602-07150.md: sec. 2.4.1 and 2.4.3; a case study shows one phrasing change flipping the outcome

## History
- 2026-11-16 b17: created from On Randomness in Agentic Evals
