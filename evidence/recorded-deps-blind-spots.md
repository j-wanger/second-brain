---
name: Recorded-dependency test selection has named blind spots
kind: finding
attached_to:
  - {to: guard-fails-closed, as: evidence+}
---
A test selector built on modules each test loaded misses files read with fs, externalized imports, files whose times a checkout set in the past, and a file no test loaded last time; a newly created .env file is missed.

## Sources
- notes/items/vitest-dev-config-experimental.md: Vitest docs and source read, not run; the new-.env miss verified in dependencies.ts

## History
- 2026-11-16 b40: created from the Vitest experimental config docs
