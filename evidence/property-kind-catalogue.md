---
name: "Give the test writer a short catalogue of property kinds"
kind: technique
attached_to:
  - {to: independent-verifier, as: technique}
---
Give the test-writing agent a short catalogue of property kinds: invariants, round trip, inverse operations, multiple implementations, idempotence or commutativity, confluence, metamorphic relations, and no-crash on one entry point.

## Sources
- notes/items/arxiv-org-abs-2510-09907.md: hypo.md step 3
- notes/items/gh-mmaaz-git-agentic-pbt.md: hypo.md step 3 catalog, same eight kinds
- notes/items/arxiv-org-abs-2610-34487.md: Agentic-PBT prompt hypo.md, part 1; not ablated on its own
- notes/items/red-anthropic-com-2026-property-based-testing.md: the hypo command; not ablated here

## History
- 2026-11-16 b55: created, from the agentic PBT paper note
- 2026-11-16 b55: Sources line added, from the agentic-pbt repo note
- 2026-11-16 m-b55: merged in property-pattern-catalogue (b56 and b58, same hypo.md catalogue of eight property kinds); its two Sources lines moved here
