---
name: Triggers that act only when unchecked beat a canary defense
aliases: [conditional triggers]
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
---
A secret-canary defense fell to 76% attack success blind, and to 95% with conditional triggers that act only when not being checked.

## Sources
- notes/items/arxiv-org-abs-2510-09023.md: Section 5; a second canary defense fell when the attack redefined the task

## History
- 2026-11-16 b9: created from The Attacker Moves Second
- 2026-11-16 f-b9: statement now calls the defense a secret-canary defense, as the note does (verifier b9: 're-runs the agent with a secret check' is a mechanism the note never states)
