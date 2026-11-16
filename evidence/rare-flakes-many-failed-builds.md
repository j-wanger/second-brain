---
name: Rare flaky runs caused a visible share of failed builds
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
At Microsoft, 0.02% of test runs were flaky, yet they would have caused 5.7% of failed builds. On Travis, 47% of restarted failing builds passed.

## Sources
- notes/items/doi-org-10-1145-3476105.md: a 2021 flaky-test survey, Sec. 4, Table 7
- notes/items/arxiv-org-abs-2003-11772.md: the primary study: 1.72% of 3,286,773 builds were restarted; 46.77% of restarted red builds went green; restart counts are lower bounds

## History
- 2026-11-16 b35: created from the flaky-test survey
- 2026-11-16 b41: Sources line from the Travis CI restarted-builds study (the Travis figure's origin)
