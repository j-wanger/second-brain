---
id: harness-engineering/9
theme: harness-engineering
question: What happens to input that arrives while an agent is working
status: proposed
ideas:
- busy-agent-input-steered-or-queued
- deliver-messages-when-agent-idle
---
**Default:** Input sent to an agent while it works is steered into the running turn at a safe point or queued for after the turn, and never dropped, even when a steer fails [[busy-agent-input-steered-or-queued]]. When agents running at once can message each other, hold a message for a busy agent and deliver it as one batch once it is idle [[deliver-messages-when-agent-idle]].
**Why:** Agents then do not interrupt each other mid-task [[deliver-messages-when-agent-idle]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
