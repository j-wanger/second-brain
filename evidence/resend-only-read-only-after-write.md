---
name: "After a request was written, re-send only read-only actions"
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Retry transient connection errors up to 5 times, but once a request was written re-send only read-only actions; a mutating one (click, fill, eval, navigation) fails as outcome_unknown so the agent inspects state before retrying.

## Sources
- sources/repos/vercel-labs__agent-browser.md: cli/src/connection.rs; MAX_RETRIES 5 (unmeasured)

## History
- 2026-11-18 b162: created from the agent-browser repo study; splits retries by whether the action is safe to repeat, not only by whether it was sent
