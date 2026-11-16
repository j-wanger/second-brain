---
name: A tenth of strengthened test sets rejected valid fixes
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Manual review found 53 of 500 instances (10.6%) whose model-generated strengthening tests were overfitted and rejected valid fixes; they had to be hand-corrected.

## Sources
- notes/items/arxiv-org-abs-2603-00520.md: SWE-ABS section 4; the method is not fully automatic

## History
- 2026-11-16 b13: created from SWE-ABS
