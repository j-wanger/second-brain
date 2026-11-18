---
name: "Measure each rule's compliance turn by turn"
kind: technique
attached_to:
  - {to: score-each-demand, as: technique}
---
Compliance with a rule given once can fall as a conversation grows, and rules fall at different rates. Score each rule at each turn, not once per conversation.

## Sources
- sources/repos/YeranG30__alignment-decay.md: the framework scores 8 rules by deterministic checks at each turn and reports the turn where each rule's compliance falls below half, through the technique safe-turn-depth

## History
- 2026-11-18 c: demoted from idea measure-rule-compliance-per-turn: 'Score each rule at each turn' adds a per-turn setting to 'Score each demand as checked in the output, not only whether the task passed'.
