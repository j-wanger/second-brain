---
name: Run skill evals on other agent CLIs with the operator's setup excluded
kind: technique
attached_to:
  - {to: bound-eval-sandbox-by-information, as: technique}
---
Run skill evals on the other agent CLIs, not the calling one, with the operator's user config, skills and auto memory excluded; draw read-only limits with a tool deny list, since an allow list only pre-approves tools.

## Sources
- sources/repos/EveryInc__compound-engineering-plugin.md: the eval host code disables auto memory, which would read and write the operator's own project memory, and sets disallowed tools because skip-permissions leaves every other tool callable

## History
- 2026-11-17 b93: created from the compound-engineering plugin repo study
