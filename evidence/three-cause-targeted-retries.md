---
name: Retry a failed test three ways, one per suspected cause
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
On a test failure, retry in the same process (randomness, races), with simulated time shifted forward (time assumptions), and on a fresh host and database (order, shared state); which one passes hints at the cause.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub's detection since the rework

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
