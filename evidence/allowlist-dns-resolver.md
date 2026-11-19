---
name: The resolver serves only allowlisted names
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
  - {to: lethal-trifecta, as: technique}
---
Close the name-resolution channel: the environment's DNS resolver serves only an allowlist of domains and record types, so blocking HTTP egress does not leave DNS as a way out.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: OpenAI's fix after the DNS incident; secondary coverage only

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
- 2026-11-19 b168: attached to lethal-trifecta as technique (promotion pass): closing DNS removes a way out that blocking HTTP egress leaves, part of cutting the outbound leg
