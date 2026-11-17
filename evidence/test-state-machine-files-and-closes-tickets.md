---
name: A per-test state machine files and closes flake tickets
kind: technique
attached_to:
  - {to: exceptions-retire-by-check, as: technique}
---
Track each test through states (new, stable, unstable, disabled, deleted) with enter and exit actions: entering unstable files a ticket, and entering stable or deleted closes it.

## Sources
- notes/items/uber-com-blog-flaky-tests-overhaul.md: Uber's Testopedia; no measurement of the state machine alone

## History
- 2026-11-16 b48: created from Uber's flaky-tests overhaul post
