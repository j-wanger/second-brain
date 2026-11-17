---
name: Give the agent a short catalogue of property patterns
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
When an agent proposes test properties, give it a short catalogue: invariants, round trips, inverse operations, fast-vs-reference implementations, idempotence and commutativity, confluence, metamorphic relations, and "does not crash" for single-entry parsers.

## Sources
- notes/items/red-anthropic-com-2026-property-based-testing.md: the hypo command; not ablated here

## History
- 2026-11-16 b58: created from the Anthropic red team property-based testing post
