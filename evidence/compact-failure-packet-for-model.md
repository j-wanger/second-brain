---
name: Give a model one compact failure packet, not the raw log
kind: technique
attached_to:
  - {to: feedback-names-the-failure, as: technique}
---
On a test failure, build one markdown packet for the model: a short instruction, the test name and location, the error messages and a compact snapshot of the page state, instead of a raw log dump.

## Sources
- notes/items/gh-microsoft-playwright.md: Playwright packages/playwright/src/errorContext.ts, page state as an aria-snapshot YAML

## History
- 2026-11-17 b75: created from Playwright
