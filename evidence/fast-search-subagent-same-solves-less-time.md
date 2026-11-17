---
name: A fast search subagent kept solves and cut time
kind: finding
attached_to:
  - {to: fan-out-only-for-separable-work, as: evidence+}
  - {to: small-model-for-narrow-helpers, as: evidence+}
---
On a hard subset of SWE-Bench Verified with Sonnet 4.5 as the main model, adding a small fast retrieval subagent solved the same number of tasks in less time.

## Sources
- notes/items/cognition-com-blog-swe-grep.md: numbers cannot be checked; the Claude Code and Cursor comparison is an informal demo

## History
- 2026-11-17 b81: created from Cognition's SWE-grep post
