---
name: A retrieval ranking gain sat inside its interval
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
In offline replay of recorded agent queries, ranked search raised first-search MRR from 0.318 to 0.405, but the confidence interval crossed zero; only pre-read Hit@3 (+10.4 points, CI +0.8 to +20.0) cleared zero.

## Sources
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: pgr offline replay with paired confidence intervals; label taken from the baseline agent's later reads

## History
- 2026-11-16 b31: created from Entire's agentic-search post
