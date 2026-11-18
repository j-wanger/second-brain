---
name: The revising agent reads review comments only from maintainers and itself
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
When collecting review comments for an agent that will revise the change, keep only those from authors whose permission lookup shows admin or write access, plus the bot's own.

## Sources
- sources/repos/microsoft__playwright.md: .github/actions/collect-review/action.yml; unmeasured

## History
- 2026-11-18 b142: created from the Playwright repo study
