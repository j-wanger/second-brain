---
name: Green rate rose after a guarded rerun command landed
status: dropped
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Monthly mean CI green rates sat at 10-21% through September 2026, then 40% in October and 47% in November, after a guarded rerun-failed-parts command landed on 2026-09-24. Whether the command caused the rise is unverified.

## Sources
- notes/items/gh-nodejs-reliability.md: the note's parse of 758 daily reports; per-attempt rate (inferred)

## History
- 2026-11-16 b22: created from Node.js reliability reports
- 2026-11-16 f-b22: dropped (verifier b22, log 2780: the rate is per attempt, so reruns add green attempts and the rise says nothing for classifying by cause); dates kept in the Sources line of guarded-failed-part-rerun with the caveat
