---
name: A bare rejection caught up with named failing tests after about three rounds
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
  - {to: count-feedback-rounds, as: evidence+}
---
Naming the failing tests once repaired as much as repeating a bare rejection for about three rounds (4 for one model, 3 for another); eight bare rounds lifted repair from 30 to 54-59%, leaving more than 40% of misses unrepaired.

## Sources
- sources/repos/amazon-agi__BOBA-bench.md: PAPER_NUMBERS.json, two models under the earlier one-conversation protocol; two denominators, and "more than 40%" is a bound
- conflicts with: named-failing-tests-beat-bare-bit

## History
- 2026-11-17 b113: created from the BOBA-bench repository
