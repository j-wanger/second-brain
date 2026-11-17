---
name: Mark a test unstable on one failure in a window, stable after N passes
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Mark a test unstable if it fails once in its last X runs, and stable again only after N consecutive passes; use a percentage rule instead for integration tests.

## Sources
- notes/items/uber-com-blog-flaky-tests-overhaul.md: X and N not given; the 2021 Java post used 100 consecutive passes at thousands of runs a day

## History
- 2026-11-16 b48: created from Uber's flaky-tests overhaul post
