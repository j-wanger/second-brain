---
name: In one replay of 15 real test logs, a shadow-mode judge got 0 candidates, stalling its promotion
kind: finding
attached_to:
  - {to: decision-point-off-shadow-active, as: evidence-}
---
Replaying 15 test logs from two days of one developer's work gave 0 candidates for a shadow-mode judge, since real logs lacked the passing output its synthetic samples targeted; promotion waits on real data that may take long.

## Sources
- sources/repos/qybaihe__mu.md: kyrn/docs/09-test-log-admission.en.md; the judge was never called in the replay; neither shadow accuracy nor a promotion was measured

## History
- 2026-11-23 b181: created; promoting a decision point only on real-session numbers stalls when real traffic rarely reaches it
