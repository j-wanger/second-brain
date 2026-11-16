---
name: Voting and reward models plateau far below coverage
kind: finding
attached_to:
  - {to: independent-verifier, as: evidence+}
---
On MATH, coverage rose from 82.9% to 98.4% between 100 and 10,000 samples, but majority vote and a reward model stayed near 40-41% and plateaued around 100 samples: rare correct samples never win a vote.

## Sources
- notes/items/arxiv-org-abs-2407-21787.md: Brown et al., Sec. 4.1; the gain from more samples goes to whoever can pick the right one

## History
- 2026-11-16 b16: created from Large Language Monkeys
