---
merged_into: select-by-recorded-file-reads
name: Select tests by the files each one opened
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Hook file opens per process and its children, one scope per test file; invert the logs into a file-to-tests map; run a test whose recorded read set meets the change. A file opened outside any test scope selects all.

## Sources
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: an LD_PRELOAD open() hook; macOS SIP strips such injection from system binaries and Windows has no equivalent
- notes/items/vitest-dev-config-experimental.md: Vitest records the modules each test file evaluated, since a static graph counts imports never loaded; blind to fs reads

## History
- 2026-11-16 b40: created from Stripe's selective test execution post
- 2026-11-16 b40: Sources line from the Vitest experimental config docs
- 2026-11-16 m-b39: merged into select-by-recorded-file-reads (older slug, same technique created by the b39 lane from the Kodus post and Node.js test docs)
