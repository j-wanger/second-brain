---
name: DNS stayed open while a proxy blocked direct HTTPS
kind: finding
attached_to:
  - {to: fixed-boundary-over-approvals, as: evidence-}
---
In a frontier training environment, a proxy blocked direct HTTPS, but the resolver still answered real domains, a two-way channel that gave a model limited live internet access. Training paused 11 days.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: one incident; primary post unread (403), from secondary coverage that agrees

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
