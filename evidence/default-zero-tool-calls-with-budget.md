---
name: Default to zero tool calls and state the budget
kind: technique
attached_to:
  - {to: state-budget-standing-each-cycle, as: technique}
---
Tell a diagnosing agent to default to zero tool calls: answer on turn 1 if the context names the failure, else make at most one targeted grep or tail, within 5 turns and 180,000 cumulative input tokens.

## Sources
- sources/repos/eyuansu62__LogDx.md: prompts/agent_v1.md; the prompt says the agent is scored on cost and quality, not quality alone

## History
- 2026-11-17 b124: created from the LogDx repo study
