---
name: "Archive the cheapest candidate for each goal"
kind: technique
attached_to:
  - {to: search-from-an-archive, as: technique}
---
Keep one archived candidate per goal, such as a coverage goal; a new candidate that reaches the goal more cheaply, with fewer statements, replaces the incumbent.

## Sources
- notes/items/gh-se2p-pynguin.md: Pynguin ga/algorithms/archive.py _is_better_than_current

## History
- 2026-11-16 b28: created, from Pynguin
