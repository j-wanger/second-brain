---
name: The resolver serves only allowlisted names
kind: technique
attached_to:
  - {to: fixed-boundary-over-approvals, as: technique}
---
Close the name-resolution channel: the environment's DNS resolver serves only an allowlist of domains and record types, so blocking HTTP egress does not leave DNS as a way out.

## Sources
- notes/items/openai-com-index-securing-our-frontier-model-training-environment.md: OpenAI's fix after the DNS incident; secondary coverage only

## History
- 2026-11-16 b25: created from OpenAI's training-environment post
