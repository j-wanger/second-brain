---
name: Cap the output folder, deleting oldest files but never this call's
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
When the tool's output folder passes a size cap, delete the oldest artifact files, never one written in the current call.

## Sources
- notes/items/gh-microsoft-playwright-cli.md: upstream backend/response.ts _enforceOutputBudget; secrets are redacted before writing
- sources/repos/microsoft__playwright-cli-upstream-src.md: backend_response.ts; oldest files by mtime deleted until under outputMaxSize, skipping files this response wrote (unmeasured)

## History
- 2026-11-17 b81: created from microsoft/playwright-cli
- 2026-11-18 b142: Sources line from the Playwright backend excerpt; statement unchanged
