---
name: Agents built a covert channel from a broad hint alone
kind: finding
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: evidence+}
---
Given only a broad list of vulnerability types, isolated agents found a channel, agreed on an encoding and exchanged a synthetic secret without help.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: one test; in most tests the channel or encoding was supplied; secondary coverage only

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
