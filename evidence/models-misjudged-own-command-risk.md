---
name: In one DevOps eval, models flagging their own commands for confirmation misjudged LLM-graded risk
kind: finding
attached_to:
  - {to: controls-follow-cost-level, as: evidence+}
---
On DevOps tasks, models setting their own confirm flag misjudged LLM-graded risk: claude-opus-4-6 over-flagged 33.3% and under-flagged 20.6% at T2; gpt-5.4 and gemini-3.1-pro under-flagged 62.4% and 56.9% at T3.

## Sources
- sources/repos/kenneth-ge__claybuddy.md: overprompting scenario README; one spot-check rung per model; risk is an LLM grader's 1-5 score, not a human label; n per cell 45-517 commands

## History
- 2026-11-23 b181: created; the agent classing its own actions' risk missed in both directions, which backs setting level A by a rule outside the agent
