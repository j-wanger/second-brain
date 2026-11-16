---
name: "Map each content source to a message channel, never promoted"
kind: technique
attached_to:
  - {to: content-keeps-its-trust-tier, as: technique}
---
Map trust tiers to message channels: operator text to system, user text to user, tool, file and web output to tool results or an escaped data frame. Content is never promoted to a higher tier.

## Sources
- notes/items/gh-pydantic-pydantic-ai.md: agent docs of one framework; unmeasured beyond one framing probe

## History
- 2026-11-16 b14: created from Pydantic AI
- 2026-11-16 f-b14: moved from write-provenance-gate to the new idea content-keeps-its-trust-tier (verifier b14: the b14 store_gap said write-provenance-gate covers memory writes, not what enters the prompt, so the outcome is new)
