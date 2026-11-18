---
name: Word a routing deny as a redirect to a working tool
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
A routing deny names the alternative tool with a ready call, affirms it can do the job and gives a retry hint; "blocked" wording is kept for security denials, and no redirect fires while the alternative is not ready.

## Sources
- sources/repos/mksglu__context-mode.md: hooks/core/routing.mjs and docs/adr/0003 (unmeasured)

## History
- 2026-11-18 b142: created from the context-mode repo study
