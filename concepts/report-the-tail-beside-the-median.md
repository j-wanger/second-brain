---
name: Report the slow tail beside the median
aliases: [P75 beside median, tail share of total time]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: no-weighted-composite-score, type: supports, why: "both say one summary number hides where the effect sits; there across task classes, here across a skewed distribution"}
---
When durations or costs are skewed, report a tail percentile and the tail's share of the total beside the median. A median-only target hides where most time goes, and the tail is what people complain about.

## Implementations
- notes/items/engineering-fb-com-2022-11-16-culture-meta-code-review-time-improving.md: Meta made P75 time in review its goal metric, not the median, since the median review took a few hours yet developers still complained
- notes/items/gh-uw-syfi-tracelab.md: the share of calls over one minute beside their share of time is the number that points at a cut
- notes/items/gh-owainlewis-machinist.md: before adding a round cap, count rounds per task; a cap trims the slowest tasks, not the median (inferred, unmeasured)

## History
- 2026-11-16 b44: created from Meta's code review time post; no idea covered summarising a skewed duration by its tail; tail-tracks-dissatisfaction and slowest-quarter-holds-most-hours attached
- 2026-11-16 f-b47: refined with TraceLab (verifier b47, log 7033: the b47 line was logged but never written); statement unchanged
- 2026-11-16 b66: refined with Machinist; statement unchanged
- 2026-11-17 b72: sequential-stops-mostly-futility (evidence+) attached from SPRT-z; statement unchanged
