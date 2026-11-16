---
name: Green rate rose after a guarded rerun command landed
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Monthly mean CI green rates sat at 10-21% through September 2026, then 40% in October and 47% in November, after a guarded rerun-failed-parts command landed on 2026-09-24. Whether the command caused the rise is unverified.

## Sources
- notes/items/gh-nodejs-reliability.md: the note's parse of 758 daily reports; per-attempt rate (inferred)

## History
- 2026-11-16 b22: created from Node.js reliability reports
