---
name: A test shuffler silently kept the first test first
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
Review of node:test's order randomization found the first declared test always ran before shuffling began; deferring the first start fixed it, and a test now pins seeds 0, 1 and 2 to exact orders. Sequentially awaited subtests stay unshuffled.

## Sources
- notes/items/gh-nodejs-node-pull-61747.md: found in PR review, from the diff; the awaited-subtest gap is documented

## History
- 2026-11-17 b78: created from Node PR 61747
