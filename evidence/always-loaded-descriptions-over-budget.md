---
name: Always-loaded descriptions over budget made the host drop components
kind: finding
attached_to:
  - {to: keep-loaded-context-small, as: evidence+}
---
A plugin's always-loaded descriptions totalled ~50,500 characters against a 16,000-character default budget, so the host silently dropped components; ~41,400 came from example dialogs in 29 agent descriptions.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: a plan document; counts approximate; the projected reduction is an estimate, not measured

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
