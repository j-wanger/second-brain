---
name: Count a pair only when both arms had the same setup
kind: technique
attached_to:
  - {to: small-gaps-need-intervals, as: technique}
---
For pass/fail on the same items, test discordant pairs with McNemar's test, and count a pair as valid only if both arms got the same repo state, tools, limits and scorer.

## Sources
- notes/items/arxiv-org-abs-2608-13867.md: Ch 1.3; the author found his own design broken because one arm transformed the repo first; the note adds that an exact two-sided test needs at least 6 one-way discordant cells for p < 0.05

## History
- 2026-11-16 b18: created from Engineering Reliable Coding Agents
