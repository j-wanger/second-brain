---
name: Cap the output folder, deleting oldest files but never this call's
kind: technique
attached_to:
  - {to: bound-durable-records, as: technique}
---
When the tool's output folder passes a size cap, delete the oldest artifact files, never one written in the current call.

## Sources
- notes/items/gh-microsoft-playwright-cli.md: upstream backend/response.ts _enforceOutputBudget; secrets are redacted before writing

## History
- 2026-11-17 b81: created from microsoft/playwright-cli
