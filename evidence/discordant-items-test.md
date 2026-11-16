---
name: Compare two systems on the items where they disagree
aliases: [McNemar test, exact sign test on discordant items]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For two systems on the same items, test only the discordant items (one right, one wrong) with McNemar's test. A two-sided exact test needs at least 6, all one way, to reach significance; check that count before running.

## Sources
- notes/items/arxiv-org-abs-2010-06595.md: Card et al., Section 3.1; the note author's exact sign-test calculation gave power about 0.33 for 24 items, 40% discordant, 75% wins
- notes/items/arxiv-org-abs-2609-17394.md: the exact McNemar test is a two-sided binomial on discordant cells; five of five gives p = 0.0625

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-16 b7: Sources line from the SWE-bench convergence audit; statement now gives the minimum discordant count (minimal edit of an unsigned b7 statement)
