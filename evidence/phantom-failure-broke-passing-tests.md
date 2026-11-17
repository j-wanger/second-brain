---
name: A false 'you failed' made agents break passing tests
kind: finding
attached_to:
  - {to: flaky-results-mislead-agents, as: evidence+}
---
A phantom "you failed" round, sent when the work had passed, made the agent break a passing test in 3.5-11.4% of cases.

## Sources
- notes/items/arxiv-org-abs-2611-02207.md: noisy-supervisor arm with seeded false alarms

## History
- 2026-11-16 b52: created from BOBA
