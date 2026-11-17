---
name: Most main-branch CI failures at one vendor were transient
kind: finding
attached_to:
  - {to: retry-only-on-the-cause, as: evidence+}
---
At one CI vendor, about 90% of failures on main were transient, and about 15% of failures on pull request branches were flaky tests.

## Sources
- notes/items/julien-danjou-info-blog-your-ci-pipeline-wasnt-built-for-this.md: the vendor's own numbers, unverified; the author says to discount him

## History
- 2026-11-16 b64: created from Danjou's CI-for-agents post
