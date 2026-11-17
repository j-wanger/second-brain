---
name: Rules from a policy document or tool held better than user-stated ones
kind: finding
attached_to:
  - {to: rule-channel-changes-compliance, as: evidence+}
---
With full context, rules delivered as a retrieved organization document or a policy tool were violated in 0% of runs, against 25.0% when the user stated the rule and 16.1% when the agent wrote it to a file.

## Sources
- notes/items/arxiv-org-abs-2611-03223.md: ARCBench delivery channels c1-c4; 17 refuse-or-comply cases, not code quality

## History
- 2026-11-16 b59: created from ARCBench
- 2026-11-16 f-b59: moved from enforce-advice-at-action-points to the new rule-channel-changes-compliance (verifier b59, log 9127): the store_gap said no idea covered the delivery channel, so it was not the nearest idea's evidence
