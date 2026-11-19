---
name: Skipping a wasted action saved more than its own cost
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: mixed}
---
Savings were 1.3-2.8x the cost attributed to the removed waste, because a skipped re-run also skips the reasoning that follows it.

## Sources
- notes/items/arxiv-org-abs-2609-30725.md: section 4.1

## History
- 2026-11-16 b52: created from the cost-inefficient behaviours paper
- 2026-11-18 f-assess: also attached to judge-part-changes-by-whole-run as evidence- (assessment item 6): a part's measured share understated the whole-run effect, so a small share need not move little when the part triggers later work
- 2026-11-18 x: attached both for and against judge-part-changes-by-whole-run; now one mixed attachment (owner ruling: mixed type)
