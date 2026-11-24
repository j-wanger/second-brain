---
name: "On one recorded action-guard corpus, raising a judge's hold cutoff from 0.7 to 0.9 cut false alarms"
kind: finding
attached_to:
  - {to: thresholds-need-provenance, as: evidence+}
---
On one recorded action-guard corpus, the judge erred 15% of the time below confidence 0.8 and under 1% above; a 0.9 hold cutoff chosen on one half removed about 52 false alarms on the other half, losing no true catch.

## Sources
- sources/repos/DevMortimer__pi-warden.md: CHANGELOG; replaces an unmeasured 0.7 default; corpus size not given, so the 52 has no denominator; calls scored 0.5 to 0.9 now warn instead of holding (the case to avoid)

## History
- 2026-11-23 b180: created from pi-warden note item 25 (removal lens)
