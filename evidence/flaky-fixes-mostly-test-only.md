---
name: Most JavaScript flaky-test fix commits changed only test code
kind: finding
attached_to:
  - {to: time-bound-measures-the-platform, as: evidence+}
---
Of 358 JavaScript flaky-test commits, developers labelled 295 (82%) fixes, 23 improvements, 26 skips, 8 quarantines and 6 removals; 350 changed only test code and 8 touched the code under test.

## Sources
- notes/items/arxiv-org-abs-2207-01047.md: fix is a label from commit text; nothing was re-run, many fixes add time, and the authors say fixes may not fully remove the flakiness

## History
- 2026-11-16 b41: created from the JavaScript flaky-test study
