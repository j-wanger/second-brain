---
name: Have a check writer run its draft on the real repository first
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
When a model writes a rule check, have it run the draft against the real repository before answering; if the draft flags many legitimate files, narrow its trigger scope or tighten its fail condition, then run it again.

## Sources
- sources/repos/reSHARMA__ContextCov.md: an in-prompt self-validation step in the check generator; whether it cuts false flags is unmeasured

## History
- 2026-11-18 b152: created from the ContextCov repo study
