---
name: CI job time varied more than the expected speed gain
kind: finding
attached_to:
  - {to: small-gaps-need-intervals, as: evidence+}
---
On one project's hosted Windows CI, shard jobs took 7.7 to 14.5 minutes from run to run, a spread larger than the minute-scale gain a disk change was expected to give.

## Sources
- notes/items/ichard26-github-io-blog-2025-03-faster-pip-ci-on-windows-d-drive.md: the note author's read of one day's runs

## History
- 2026-11-16 b39: created from the pip Windows CI post
