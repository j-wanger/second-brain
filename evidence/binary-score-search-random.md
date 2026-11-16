---
name: A binary success score left the search random
aliases: [critic 1-10 score]
kind: finding
attached_to:
  - {to: search-on-denser-proxy, as: evidence+}
---
In an LLM-mutator attack search, a binary success score made the search random, so a critic model turned the victim's output into a 1-10 score to guide it.

## Sources
- notes/items/arxiv-org-abs-2510-09023.md: Appendix D; the note says the critic-scored search needed manual checks of each success

## History
- 2026-11-16 b9: created from The Attacker Moves Second
