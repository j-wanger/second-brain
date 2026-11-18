---
type: problem
name: untrusted input steers the agent
aliases: []
status: agreed
---
When an agent reads text an attacker can influence (a web page, an issue, a tool result), that text can steer its next actions, so it leaks private data or takes actions its owner never asked for.

## Ideas
- content-keeps-its-trust-tier
- keep-private-values-out-of-context
- lethal-trifecta
- model-traffic-intermediary-is-a-party
- pin-installed-agent-tooling
- simulated-attackers-pass-when-goal-fails
- tool-descriptions-are-untrusted-input
- untrusted-input-cannot-choose-actions
- vet-skill-by-full-content

## Also relevant
- agent-writable-state-is-attack-surface
- fixed-boundary-over-approvals
- test-defenses-against-adaptive-attackers

## History
- 2026-11-16 f7: proposed in b6 (hubs/proposed); verifier b6: a real gap, no hub covers an attack within one session; promoted unsigned in f7
- 2026-11-16 f7: signed off in the Atlas
