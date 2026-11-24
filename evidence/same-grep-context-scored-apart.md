---
name: Identical context, two runs of one debugger, a 0.040 apparent gain
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On 5 holdout cases a hybrid reducer routed every case to grep, so the debugger saw the grep arm's context, yet scored 0.714 against 0.674; one stress case given grep in both arms fell from 0.775 to 0.543.

## Sources
- sources/repos/eyuansu62__LogDx.md: legacy e5 report, temperature 0 but not deterministic; the authors report the +0.040 as a hybrid gain, so reading it as rerun noise is the note's, from the per-case routing table

## History
- 2026-11-23 b179: created from LogDx note item 12 (measurement lens)
