---
name: A one-reference test score is about twice the panel score
aliases: [RAR vs JSF]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
On 300 tasks the best configuration passed the reference check 59.67% of the time but the full panel 28.00%. On 50 tasks a fixed suite fell from 49.33% to 23.33% as valid and invalid candidates were added.

## Sources
- notes/items/arxiv-org-abs-2610-12289.md: TestPrism Table 2 and Sec 4.2; five of six model families rejected invalid code better than they accepted valid alternatives; one paper, no released code or panels

## History
- 2026-11-16 b7: created from TestPrism
