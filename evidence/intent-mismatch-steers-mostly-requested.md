---
name: "An intent-mismatch score with AUROC 0.815 on 140 calls still sent 36 wrong steers of 37"
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
On 140 sampled calls labelled blind to the score, an intent-mismatch score separated differing calls at AUROC 0.815, yet of the 37 steers that would reach the agent, 36 were calls the plan or user had asked for.

## Sources
- sources/repos/DevMortimer__pi-warden.md: CHANGELOG; one guard, 140 sampled calls; the verdict is now trace-only, with the score and counters kept (the case to avoid)

## History
- 2026-11-23 b180: created from pi-warden note item 26 (removal lens)
