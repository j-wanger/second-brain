---
name: "Telling an agent a skill registry exists lowered its pass rate"
kind: finding
attached_to:
  - {to: pair-values-with-checkable-correlate, as: evidence+}
---
An unlabeled 80-skill registry cut pass rate from 0.70 to 0.26; only saying a registry exists cut it to 0.32, as the agent took the wrong community convention unverified. A VALIDATED label restored 0.76, not significantly above none.

## Sources
- sources/repos/veriker__admit-only-what-rederives.md: EXPERIMENT_ARC_NOTE.md; n=50 per arm, Sonnet only, one contested convention; label uplift over no registry not shown (p=0.68)

## History
- 2026-11-18 b162: created from a second admit-only-what-rederives note; loaded guidance was adopted without checking
