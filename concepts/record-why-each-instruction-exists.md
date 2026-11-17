---
name: Record why each instruction line exists, for its maintainers
aliases: [instruction files only grow, maintainer comments]
kind: principle
parent: note-is-a-bet
hubs:
  - {hub: store-fills-with-the-wrong-things, role: primary}
  - {hub: context-budget, role: also}
relations:
  - {to: exceptions-retire-by-check, type: overlaps, why: "shared: each entry carries what decides its retirement; differs: that one is an exit condition code checks, this one is the failure behind an instruction and whether it recurred"}
---
Applied to instruction files: they only grow, since a line's reason is cheap to note when added and costly to rebuild later. Record each line's failure and whether it recurred, where maintainers see it and the agent does not.

## Implementations
- notes/items/arxiv-org-abs-2608-11095.md: field study of agent instruction files in 1,867 repos, then a controlled test of per-instruction comments a maintainer model reads and code strips before the executor sees the prompt
- notes/items/arxiv-org-abs-2610-31715.md: cites the argument that rules without a reason become too risky to delete, so files grow (cited abstract only)

## History
- 2026-11-16 b61: created from arXiv 2608.11095; no idea covered why instruction files only grow or how to make lines retirable
- 2026-11-16 b61: refined with the AGENTS.md census (arXiv 2610.31715); statement unchanged
- 2026-11-16 b64: skill-upkeep-mostly-additive (evidence+) attached from the skill-evolution mining study; statement unchanged
