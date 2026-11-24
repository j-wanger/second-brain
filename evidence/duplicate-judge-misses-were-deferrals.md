---
name: "A duplicate judge's misses were deferrals to a person, not wrong merges"
kind: finding
attached_to:
  - {to: grader-surfaces-uncertainty, as: evidence+}
---
Judging whether a held memory page duplicates another, three models merged 69/75, 64/75 and 60/75 true duplicates with 0/144 hard failures; every missed duplicate was a needs-human deferral.

## Sources
- sources/repos/garrytan__gbrain.md: evals/content-repair-judgment/README.md; 48 synthetic pairs written by the experimenting agent, no human review; three runs per model

## History
- 2026-11-23 b177: created from gbrain note item 43 (measurement lens)
