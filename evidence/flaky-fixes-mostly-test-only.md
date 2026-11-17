---
name: Most JavaScript flaky-test fix commits changed only test code
kind: finding
attached_to:
  - {to: flaky-defect-sits-in-the-test, as: evidence+}
---
Of 358 JavaScript flaky-test commits, developers labelled 295 (82%) fixes, 23 improvements, 26 skips, 8 quarantines and 6 removals; 350 changed only test code and 8 touched the code under test.

## Sources
- notes/items/arxiv-org-abs-2207-01047.md: fix is a label from commit text; nothing was re-run, many fixes add time, and the authors say fixes may not fully remove the flakiness

## History
- 2026-11-16 b41: created from the JavaScript flaky-test study
- 2026-11-16 f-b41: moved from time-bound-measures-the-platform to the new idea flaky-defect-sits-in-the-test (verifier b41, log 5603): test-only fix counts do not support the timing claim
