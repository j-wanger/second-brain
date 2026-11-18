---
name: Retry a classified transient tool failure once, then name a fallback
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Classify a tool failure: return a non-retryable error to the model to revise; retry a transient one once; after a second failure tell the agent to use another tool, and warn after two fallbacks in a session.

## Sources
- sources/repos/hyang0129__onlycodes.md: exec-server.js (unmeasured)

## History
- 2026-11-17 b131: created from the onlycodes repo study
