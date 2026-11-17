---
name: Execute the correct action each step to attribute failure to that step
kind: technique
attached_to:
  - {to: fork-state-per-stage, as: technique}
---
In a multi-step evaluation, execute the correct action at each step whatever the agent chose, so each step starts from correct state and a failure is attributed to that step's context, not to an earlier mistake.

## Sources
- notes/items/arxiv-org-abs-2602-20426.md: Trace-Free+ section 4.1, step-wise teacher forcing with ground-truth scoring and no model judge

## History
- 2026-11-17 b80: created from Trace-Free+
