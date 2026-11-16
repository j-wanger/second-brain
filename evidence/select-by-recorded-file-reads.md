---
name: Select tests by the files each one was seen reading
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Record, through a preload hook on module loads and file reads, every repo file each eval or test reads; rerun one only when a recorded file changed, and fail if a recorded file lies outside the CI path filter.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: evals/shared/trace-loaded.js; misses reads by child processes and newly added files, so a periodic full run stays (inferred)
- notes/items/nodejs-org-api-test-html.md: node:test watch mode records every module each test process loaded and restarts only the owners of a changed module; blind to spawned processes and text reads; no path-filter check
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: an LD_PRELOAD open() hook following child processes, one scope per test file; a file opened outside any test scope selects all; macOS SIP strips such injection from system binaries and Windows has no equivalent
- notes/items/vitest-dev-config-experimental.md: Vitest records the modules each test file evaluated, since a static graph counts imports never loaded; blind to fs reads

## History
- 2026-11-16 b39: created from the Kodus recall post
- 2026-11-16 b39: Sources line added from the Node.js test runner docs
- 2026-11-16 m-b39: merged record-each-tests-read-set (b40 lane duplicate: the same technique, select a test when its recorded read set meets the change); its Stripe and Vitest Sources lines moved here, the Stripe gloss carrying its outside-any-test-scope rule; statement unchanged
