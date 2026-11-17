---
name: Stop a paired comparison when the lead reaches 2 sqrt(N)
kind: technique
attached_to:
  - {to: many-comparisons-inflate-the-best, as: technique}
---
To look after every observation without inflating false positives: fix N in advance, count successes per arm, stop with a winner when T-C reaches 2 sqrt(N), and with no winner when T+C reaches N. Never stop earlier or extend N.

## Sources
- notes/items/evanmiller-org-sequential-ab-testing-html.md: Miller's procedure; the two-sided 2.25 sqrt(N) rule is an approximation he was unsure of

## History
- 2026-11-16 b67: created from Evan Miller's sequential A/B testing post
