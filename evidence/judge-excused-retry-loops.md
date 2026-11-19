---
name: A waste judge scored less waste while spend rose
kind: finding
attached_to:
  - {to: score-process-from-the-log, as: evidence-}
---
Harness bugs such as a wrong Python environment caused retry loops. With the network removed, output rose but judged waste fell, because the judge called each retry reasonable, so a judged waste rate can fall while spend rises.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: §5-7; the note warns never to use such a judge as a stall or cost gate

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-19 b169: moved from check-the-scoring-instrument to score-process-from-the-log (consolidation): a judged waste rate fell while spend rose, limiting a judged process score
