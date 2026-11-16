---
name: Select tests by recorded coverage, with rules that run everything on doubt
kind: technique
attached_to:
  - {to: guard-fails-closed, as: technique}
---
Rerun only tests whose recorded executed code changed, fastest first, and keep safety rules: new tests always run, last-failed tests always run, and a change of installed packages or interpreter runs everything.

## Sources
- notes/items/gh-tarpas-pytest-testmon.md: testmon_core.py and its environment rows; named-test and filter options turn deselection off
- notes/items/stripe-dev-blog-selective-test-execution-at-stripe-fast-ci-for-a-50m-line-ruby-m.md: previously failing tests always rerun, tests that glob or discover files always run, and a file read outside any test scope selects every test
- notes/items/vitest-dev-config-experimental.md: a test file that failed in its last run joins every selection until it passes, since the cause can lie outside its recorded files

## History
- 2026-11-16 b38: created from pytest-testmon
- 2026-11-16 b40: Sources line from Stripe's selective test execution post
- 2026-11-16 b40: Sources line from the Vitest experimental config docs
