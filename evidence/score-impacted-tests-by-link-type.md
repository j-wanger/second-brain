---
name: Score impacted tests by link type and select in confidence tiers
kind: technique
attached_to:
  - {to: self-correction-needs-external-signal, as: technique}
---
Score each test linked to a change by link type (direct 0.95, coverage 0.8, transitive 0.7, imports 0.5) blended with link confidence, then select tests in tiers (0.8 and above, 0.5-0.8, below 0.5) up to a cap.

## Sources
- sources/repos/pepealonso95__TDAD.md: tdad/src/tdad/analyzer/impact.py balanced mode (unmeasured)

## History
- 2026-11-18 b148: created from the TDAD repo study
