---
name: Re-review only changed and covering tests, with a full-review fallback
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
After a code change, send the test reviewer only changed tests and tests covering changed files; fall back to a full review when no manifest exists, a change has no covering test, or the delta exceeds 50% of staged tests.

## Sources
- sources/repos/nirecom__agents.md: docs/history.md, hooks/workflow-gate/review-scope-delta.js (unmeasured)

## History
- 2026-11-18 b144: created from the nirecom/agents repo
- 2026-11-19 b169: moved from keep-loaded-context-small to bind-check-to-hash (consolidation): same design as review-delta-carry-findings, a technique there
