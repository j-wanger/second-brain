---
name: The scoring code is part of the measurement; check it
aliases: [instrument errors, harness audit, silent grader bugs]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
  - {hub: unchecked-verdicts, role: also}
relations:
  - {to: grader-surfaces-uncertainty, type: overlaps, why: "shared: a broken setup must fail loudly, not fall back; differs: this covers counting, cost and record-keeping code, not one verdict"}
  - {to: preregister-runs-keep-failures, type: supports, why: "an ungraded run silently stored as a failure is a dropped outcome by another route"}
---
The code that grades, logs, replays and costs a run can fail silently yet print a plausible number. Check it with invariants before trusting scores: the graded fraction, a replay that reproduces recorded results, and who wrote each record.

## Implementations
- notes/items/arxiv-org-abs-2611-04399.md: Silent Instrument Errors audits HAL and tau2-bench archives and finds ungraded runs scored as failures, doubled cost, grader actions in agent records, and a name check that fell to a default path

## History
- 2026-11-16 b4: created from Silent Instrument Errors Reorder Agent Leaderboards; partial overlap with grader-surfaces-uncertainty
- 2026-11-16 b7: regrade-flip-count attached (Li Haoyi's flaky tests post); statement unchanged
