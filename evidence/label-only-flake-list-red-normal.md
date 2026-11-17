---
name: Retries plus a list that only labels made red builds normal
kind: finding
attached_to:
  - {to: fix-the-flaky-head, as: evidence+}
  - {to: fix-the-flaky-head, as: evidence-}
---
One project that retried and labelled flakes (with no fix trigger, in the note's reading) carried over 100 flaky files, one flaking in 36 of 80 builds; its own guide says merged-PR builds usually report failed because of flaky tests.

## Sources
- notes/items/gh-oven-sh-bun-blob-main-scripts-runner-node-ts.md: Bun's flaky list and its agent skill text

## History
- 2026-11-16 b46: created from Bun's runner script
- 2026-11-16 f-b46: also attached as evidence- on fix-the-flaky-head (verifier b46, log 6734): labelled retries left builds usually red, a limit on the containment clause; 'no fix trigger' marked as the note's reading
