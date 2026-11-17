---
name: "Prompt style moved test smells but did not remove them"
kind: finding
attached_to:
  - {to: passing-code-still-erodes, as: evidence+}
---
Prompt style moved Assertion Roulette from 20.9% (guided ToT) to 54.8% (zero-shot) and Lazy Test from 26% to 74%, but prompting alone removed neither; Kruskal-Wallis found no significant non-linear effect of any attribute (all p >= 0.1).

## Sources
- notes/items/arxiv-org-abs-2410-10628.md: Sections 4.x

## History
- 2026-11-16 b55: created, from the test-smell census note
