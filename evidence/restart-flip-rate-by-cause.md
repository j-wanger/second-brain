---
name: CI restart outcomes depended on the failure's cause
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
Restarted builds that failed on dependency install went green over 78% of the time, those failing tests about 55%; restarted green builds stayed green 92.62% of the time, a wasted rerun.

## Sources
- notes/items/arxiv-org-abs-2003-11772.md: Travis CI, 2019; reasons found for only 19,730 of 56,522 restarted builds; only builds a person chose to restart

## History
- 2026-11-16 b41: created from the Travis CI restarted-builds study
