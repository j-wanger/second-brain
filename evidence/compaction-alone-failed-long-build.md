---
name: Compaction alone did not carry a coding agent through a multi-session build
kind: finding
attached_to:
  - {to: one-unit-per-fresh-session, as: evidence+}
---
With compaction alone, a coding agent did not finish a multi-window app build. It tried to build everything at once and ran out of context mid-feature, or a later session saw progress and declared the project done.

## Sources
- notes/items/anthropic-com-engineering-effective-harnesses-for-long-running-agents.md: qualitative; the post reports no numbers

## History
- 2026-11-16 b49: created from Anthropic's long-running harness post
