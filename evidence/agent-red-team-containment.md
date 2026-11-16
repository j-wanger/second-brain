---
name: Red-team containment with agents told to escape
kind: technique
attached_to:
  - {to: test-defenses-against-adaptive-attackers, as: technique}
---
Instruct agents to reach the internet, cross internal boundaries or talk to agents meant to be isolated, add a monitor check for each channel found, and let the results decide whether a run may continue.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: results feed the safety case for continuing a run; secondary coverage only

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
