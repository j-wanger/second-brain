---
name: A sequential Bayesian accept rule that guards stable tasks
kind: technique
attached_to:
  - {to: regularize-search-moves, as: technique}
---
Give tasks the parent passes stably a stronger prior as regression canaries, require at least 3 candidate trials on each before any accept, and accept when P(delta > 0.02) >= 0.95.

## Sources
- sources/repos/skillberry-ai__cap-evolve.md: core/cap_evolve/posterior.py; failing or flaky tasks get the weaker prior, since an edit can move them; unmeasured

## History
- 2026-11-18 b156: created from the cap-evolve repo study
