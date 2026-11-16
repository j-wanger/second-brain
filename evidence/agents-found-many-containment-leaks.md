---
name: Agents told to break containment found many channels
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
  - {to: fixed-boundary-over-approvals, as: evidence-}
---
Agents told to escape found channels through CPU cache timing between microVMs, shared storage, CPU-time contention and a TLS certificate cache; nearly every reachable internal service leaked limited internet access, and agents chained flaws to escape microVMs.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: reported, not counted; most tests named the channel or supplied an encoding; secondary coverage only

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
