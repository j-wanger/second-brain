---
name: A flag turning on skip rules silently stopped 44 tests
kind: finding
attached_to:
  - {to: exceptions-retire-by-check, as: evidence+}
---
When a feature flag switched on skip rules, 44 tests silently stopped running, with nothing reporting their absence.

## Sources
- notes/items/claude-com-blog-agentic-coding-is-straining-ci-heres-how-we-scaled-test-impact-a.md: from the linked on-call post

## History
- 2026-11-16 b34: created from the test impact analysis post
