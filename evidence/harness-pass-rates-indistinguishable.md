---
name: Harness pass rates on 20 tasks could not be told apart
aliases: [harness comparison noise]
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
Comparing agent harnesses with the model held fixed on 20 workplace tasks, pass rates could not be told apart: intervals were 13 to 18 points wide, and two identical cells differed by 7.5 points.

## Sources
- notes/items/gh-garrytan-g-harness-evals.md: one program's own comparison; tasks are not coding; one comparison did not hold the network fixed; a Sonnet run had 13 of 16 tasks at ceiling; the authors disclose funding ties

## History
- 2026-11-16 b9: created from g-harness-evals
