---
name: File one flake ticket per build target, to the owning team
kind: technique
attached_to:
  - {to: fix-the-flaky-head, as: technique}
---
File one ticket per group of unhealthy tests, grouped by build target to reduce noise, and route it to the owning team with a deadline.

## Sources
- notes/items/uber-com-blog-flaky-tests-overhaul.md: Uber's workflow engine; unmeasured on its own

## History
- 2026-11-16 b48: created from Uber's flaky-tests overhaul post
