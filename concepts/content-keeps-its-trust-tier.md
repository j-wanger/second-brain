---
name: Prompt content keeps its source's trust tier
aliases: [trust tiers as channels, never promote content]
kind: principle
parent: null
hubs:
  - {hub: untrusted-input-steers-the-agent, role: primary}
relations:
  - {to: write-provenance-gate, type: overlaps, why: "shared: content is handled by where it came from; differs: that one gates memory writes and retrieval, this places content in prompt channels by tier"}
  - {to: lethal-trifecta, type: supports, why: keeps attacker-influenced text out of the channels the model treats as instructions}
---
Content entering an agent's prompt keeps the trust tier of its source and is never promoted: tool, file and web output never speaks in the operator's or user's voice.

## Implementations
- notes/items/gh-pydantic-pydantic-ai.md: one framework's context rules: tool output and file contents never go in system voice, and data frames escape every registered tag (unmeasured)

## History
- 2026-11-16 f-b14: created from evidence/trust-tier-channels (b14, Pydantic AI), which verifier b14 judged an item no idea covered (b14 store_gap: write-provenance-gate is stated for memory writes, not the prompt)
