---
name: Score each flaky test's impact and file an issue above a threshold
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
Give each flaky test an impact score from its failures plus the branches, developers and deploys it hit; above a threshold, open an issue automatically for whoever last changed it, with the likely introducing commit from failure history and blame.

## Sources
- notes/items/github-blog-engineering-engineering-principles-reducing-flaky-builds-by-18x.md: GitHub's process; the note judges it too heavy for a single-owner repository

## History
- 2026-11-16 b39: created from GitHub's flaky-builds post
