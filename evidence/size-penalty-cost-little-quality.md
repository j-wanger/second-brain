---
name: Dropping a quality-gated size penalty lowered quality and grew suites
kind: finding
attached_to:
  - {to: promote-loosely-select-at-the-end, as: evidence-}
---
Dropping the size penalty from a test-suite search lowered quality by 0.02 to 0.06 and grew suites 1.5 to 2.9 times.

## Sources
- notes/items/arxiv-org-abs-2610-15964.md: section 5 ablation; the penalty stays zero until quality passes 0.85

## History
- 2026-11-16 b56: created from TeSearch
- 2026-11-16 f-b56: statement and name corrected (verifier b56, log 8614): dropping the penalty cost quality, not raised it; a size preference applied during search helped, so evidence- on promote-loosely-select-at-the-end, not evidence+; rewording proposed for the signed-off statement
