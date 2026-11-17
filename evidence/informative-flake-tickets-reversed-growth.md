---
name: Flake tickets with the right information reversed the growth of unstable tests
status: dropped
kind: finding
attached_to:
  - {to: feedback-names-the-failure, as: evidence+}
---
With about 1,000 flaky tests of 600K in Go and 1K of 350K in Java, owner tickets containing the right information reversed the growth of unstable tests; a predecessor system reported an 85% drop.

## Sources
- notes/items/uber-com-blog-flaky-tests-overhaul.md: no numbers for the growth reversal or the retry reduction; the 85% is from the 2021 post

## History
- 2026-11-16 b48: created from Uber's flaky-tests overhaul post
- 2026-11-16 f-b48: dropped (verifier b48, log 7201): stated lesson, not a measurement; now an unmeasured Implementations line on feedback-names-the-failure
