---
name: Score a review pipeline's finding pool and delivered set apart
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
In a multi-stage review pipeline (finder, verifier, anchoring and severity filters), have the judge score the pool of found issues and the delivered comments separately, to see at which stage a found bug disappears.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: Kodus's eval of 136 labelled bugs from five repositories

## History
- 2026-11-16 b39: created from the Kodus recall post
