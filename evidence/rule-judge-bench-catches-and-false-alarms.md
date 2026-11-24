---
name: "A rule judge scored on labelled cases caught most violations with few false alarms"
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
  - {to: diff-only-review-misses-outside-knowledge, as: evidence+}
---
On 139 labelled cases over 17 rules, a rule judge at a 0.7 cutoff caught 62 of 68 violations with 2 false alarms in 71 clean cases; one rule was not judgeable from the changed file alone.

## Sources
- sources/repos/DevMortimer__pi-warden.md: one request per case, one run reported; a first run gave 61 of 68 before a fixture rule was reworded; 3 of that rule's 4 violations came back insufficient_context

## History
- 2026-11-23 b177: created from pi-warden note item 18 (measurement lens)
