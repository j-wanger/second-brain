---
name: Call a score drop noise only if it recovers and does not persist
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Mark a score drop as noise only when it sits inside the history noise band, some current run still reaches the baseline score, and the drop did not persist across the last two runs; otherwise mark it red.

## Sources
- notes/items/gh-jameskomo-config-drift-checker.md: tools/eval-classify.mjs (classifyCase)
- sources/repos/jameskomo__config-drift-checker.md: repo study: noiseFor widens the threshold to the case's max-minus-min score spread; the guide notes one refusal can swing a 3-run case by 0.33

## History
- 2026-11-16 b37: created from config-drift-checker
- 2026-11-17 b133: Sources line from the config-drift-checker repo study; statement unchanged
