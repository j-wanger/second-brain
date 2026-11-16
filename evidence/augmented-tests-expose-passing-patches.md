---
name: Augmented tests exposed wrong patches the original tests passed
aliases: [UTBoost]
kind: finding
attached_to:
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Adding generated tests to a coding benchmark's originals exposed wrong patches that had passed: 170 of 599 in Lite (28.4%) and 92 of 584 in Verified (15.7%); 36 instances had insufficient tests.

## Sources
- notes/items/arxiv-org-abs-2506-09289.md: UTBoost; GPT-4o judges whether the original tests cover the issue, then adds tests without removing any; about $1.60 per instance; works only where some agent passed; flags need human confirmation
- notes/items/ddkang-substack-com-p-swe-bench-verified-is-flawed-despite.md: the post; 26 of 500 Verified and 23 of 300 Lite tasks pass wrong patches; two authors agreed on each flag before a test was added; one leaderboard snapshot
- notes/items/gh-cuhk-shenzhen-se-utboost.md: the UTBoost repo; 36 confirmed augmented test sets ship in augTest.json

## History
- 2026-11-16 b16: created from UTBoost
- 2026-11-16 b20: Sources line from the UTBoost post
- 2026-11-16 b21: Sources line from the UTBoost repo; earlier UTBoost line tightened to fit the cap; statement unchanged
