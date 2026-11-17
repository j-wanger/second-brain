---
name: Split CI failures into branch-caused and infrastructure flakes
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Sort each failed CI log into branch-related failures (lint, deterministic tests in touched areas) or flakes (DNS, registry timeouts, runner start-up, rate limits, untouched code); rerun only failed flaky jobs, at most 3 per commit, then treat as real.

## Sources
- notes/items/openhands-dev-blog-20260506-the-verification-stack.md: OpenHands iterate skill; the reruns record nothing

## History
- 2026-11-16 b48: created from OpenHands' verification-stack post
