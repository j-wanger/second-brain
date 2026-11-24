---
name: In METR's follow-up developer RCT, many developers withheld tasks from the no-AI arm, so per-task randomization likely understated the speedup
kind: finding
attached_to:
  - {to: randomize-per-task-with-forecast-covariate, as: evidence-}
---
In METR's follow-up RCT (57 developers, 800+ tasks), 30% to 50% said they withheld tasks they did not want to do without AI; METR calls its speedup estimates (-18% returning, -4% new, both intervals crossing zero) likely lower bounds.

## Sources
- sources/web/metr-org-blog-2026-02-24-uplift-update.md: METR blog, February 2026; experienced open-source developers only; the sign convention is implied, not stated; METR says its time measurements are unreliable and considers randomizing at the developer level instead of the task level

## History
- 2026-11-24 b183: created; evidence- on the technique randomize-per-task-with-forecast-covariate: once developers rely on the tool, they keep tasks out of the no-tool arm, which biases a per-task randomized estimate
