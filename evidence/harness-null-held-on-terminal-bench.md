---
name: Three harnesses scored within about a point on a second benchmark, inside wide intervals
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
With one model on 53 offline Terminal-Bench 2.1 tasks, one run, three harnesses passed 39.6%, 39.2% and 38.5%, each with a Wilson 95% interval of about 26.5 to 53.1, too wide to show the harnesses equal.

## Sources
- sources/repos/YangzeLiu__what-does-a-harness-buy.md: one model, seed 1, one run; network-needing and broken tasks removed

## History
- 2026-11-17 b108: created from the harness-cost paper's data repo
- 2026-11-17 f-b108: restated (verifier b108, log 15462): one seed-1 run on 53 tasks with intervals about 26 points wide is absence of evidence, not a held no-difference result
