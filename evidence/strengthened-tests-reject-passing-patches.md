---
name: Strengthened tests rejected a fifth of passing agent patches
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Of 11,041 passing patches from the top 30 agents, 2,184 (19.78%) failed strengthened tests; the top score dropped from 78.80% to 62.20%. A harder benchmark's tests were just as weak (16.46 point average drop).

## Sources
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS; numbers after hand-fixing 53 instances; the harder-benchmark drop is on a 150-instance subset; of 100 newly rejected patches, 47% had logic errors and 35% were incomplete fixes

## History
- 2026-11-16 b13: created from SWE-ABS
