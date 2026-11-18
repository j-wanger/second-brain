---
name: Replays with unchanged skills diverged in 18% of pairs
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
An A/A run replaying past tasks with unchanged skills found 18% of pairs diverged from the recorded run, so a single replay difference could not be read as a regression.

## Sources
- notes/items/gh-lloydjf-ratchet.md: Ratchet README, not re-run; synthetic tasks; the result led to control replays
- sources/repos/lloydjf__ratchet.md: repo study, bench/results/2026-10-16/report.md: 0.18 of 122 unchanged-skill pairs diverged on the control replay

## History
- 2026-11-17 b68: created from Ratchet
- 2026-11-18 b138: Sources line from the Ratchet repo study; statement unchanged
