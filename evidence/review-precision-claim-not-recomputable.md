---
name: A reviewer's precision claim could not be recomputed from its public scorer
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
A vendor reported 1,000+ automated reviews and a 58% lower mean time to merge over six months on one repo, with precision near human level; its public scorer computes only reply ratio times 0.5 plus 0.3 if merged.

## Sources
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: vendor-reported, no baseline; the precision figure comes from a hosted signal not in the repo

## History
- 2026-11-16 b48: created from OpenHands' verification-stack post
