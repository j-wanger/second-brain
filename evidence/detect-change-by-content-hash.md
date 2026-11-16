---
name: Detect what changed by content hash of every file, not the git diff
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
For test selection, hash every file, generated ones included, and compare with the base build's inventory, because a git diff misses generated code.

## Sources
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: hashdeep against the base build's inventory

## History
- 2026-11-16 b40: created from Stripe's selective test execution post
