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
- notes/items/gh-controllablemodel-swe-skills-bench.md: a +0.3 pp mean hid about 300 discordant cells; report discordant counts and an exact sign test
- notes/items/gh-intel-dokimi.md: dokimi's McNemar exact test on discordant cells needs 6 pairs, returns no p-value rather than no effect when nothing is discordant, and flags pseudo-replication

## History
- 2026-11-16 b7: created from With Little Power Comes Great Responsibility
- 2026-11-16 b7: Sources line from the SWE-bench convergence audit; statement now gives the minimum discordant count (minimal edit of an unsigned b7 statement)
- 2026-11-16 b8: Sources line from SWE-Skills-Bench; statement unchanged
- 2026-11-16 b8: Sources line from dokimi; statement unchanged
