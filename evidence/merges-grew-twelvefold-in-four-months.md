---
name: Agent-driven merges grew more than tenfold in four months
status: dropped
kind: finding
attached_to:
  - {to: merge-gate-placement-by-merge-rate, as: evidence+}
---
One company's merges rose from about 2,500 a day to over 30,000 a day in four months, and its git mirrors stopped keeping up with about 25 million CI checkouts a day.

## Sources
- notes/items/anthropic-com-engineering-redesigning-source-control.md: May to September 2026; the post reports no conflict, red-main or latency rates

## History
- 2026-11-16 b64: created from Anthropic's source-control post
- 2026-11-17 f-b64: dropped (verifier b64, log 9991): merge volume shows the scale, not that post-merge testing pays at that scale, and the figure is already in the idea's Anthropic Implementations line
