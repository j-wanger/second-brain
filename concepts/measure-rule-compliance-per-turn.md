---
name: Measure each rule's compliance turn by turn
aliases: [rule decay over turns, safe turn depth]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations: []
status: dropped
demoted_to: measure-rule-compliance-per-turn
---
Compliance with a rule given once can fall as a conversation grows, and rules fall at different rates. Score each rule at each turn, not once per conversation.

## Implementations
- sources/repos/YeranG30__alignment-decay.md: the framework scores 8 rules by deterministic checks at each turn and reports the turn where each rule's compliance falls below half, through the technique safe-turn-depth

## History
- 2026-11-17 f-b108: created (verifier b108, log 15480): a decay metric does not carry out enforce-advice-at-action-points, and no idea covered measuring rule decay over turns, so the outcome is new; safe-turn-depth moved here
- 2026-11-17 f-b117: state-prefix-mid-workflow-case dropped (verifier b117); statement unchanged
- 2026-11-18 c: demoted to technique measure-rule-compliance-per-turn on score-each-demand: 'Score each rule at each turn' adds a per-turn setting to 'Score each demand as checked in the output, not only whether the task passed'.
