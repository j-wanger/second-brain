---
name: Repeated unadjusted tests promoted a null candidate almost always
aliases: [peeking until significant]
kind: finding
attached_to:
  - {to: many-comparisons-inflate-the-best, as: evidence+}
---
On 3,000 null paths over 24 candidates, repeated p<.05 testing promoted something 94.5% of the time; a gate funded across all candidates and looks promoted 0.0%.

## Sources
- notes/items/arxiv-org-abs-2611-03384.md: PROMOTE Sec. 5; simulated null paths, trading-rule setting

## History
- 2026-11-16 b20: created from PROMOTE
