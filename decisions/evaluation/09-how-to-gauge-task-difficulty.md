---
id: evaluation/9
theme: evaluation
question: How to gauge task difficulty
status: proposed
ideas:
- check-difficulty-labels-against-outcomes
- human-time-is-a-chosen-difficulty-scale
- understanding-not-editing-limits-agents
---
**Default:** Where difficulty is human completion time, label which humans set it, as a choice, and do not carry agent scores on one scale to another [[human-time-is-a-chosen-difficulty-scale]]. For tool-using coding agents, do not take lines edited or size alone as the gauge: understanding code, not editing it, is the hard part [[understanding-not-editing-limits-agents]].
**Why:** Human-time difficulty varies several-fold with which humans set it and misses how messy a task is [[human-time-is-a-chosen-difficulty-scale]]; agents often script around size, though the measured link to failure is weak so far [[understanding-not-editing-limits-agents]].
**Changes when:** Not stated by these ideas.

## History
- 2026-11-23: drafted from its ideas' statements (review/principles/round2.json); two verifiers passed it; not in a theme reading yet
- 2026-11-24: check-difficulty-labels-against-outcomes placed here (new in b182)
