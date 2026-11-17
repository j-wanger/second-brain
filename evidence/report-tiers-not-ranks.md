---
name: Report tiers, not ranks
aliases: [significance tiers]
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
Walk the sorted list and start a new tier when an entry differs from the tier leader at alpha 0.05. Entries in one tier are not shown different, which does not prove them equal.

## Sources
- notes/items/arxiv-org-abs-2609-17394.md: three tiers on SWE-bench Verified, two after Holm correction
- sources/repos/Adkid-Zephyr__resolution-audit.md: p5_factorial.py; top 30 (79.2% to 70.4%) fall into tiers of 8, 12 and 10

## History
- 2026-11-16 b7: created from the SWE-bench convergence audit
- 2026-11-17 b86: Sources line from the resolution-audit repo
