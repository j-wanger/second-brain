---
name: Mark the test expected-to-fail when the app is wrong
kind: technique
attached_to:
  - {to: revise-self-tests-or-code, as: technique}
---
When a test-repair agent is confident the test is right and the app is wrong, it marks the test as expected-to-fail with a comment explaining why, instead of editing the test to pass.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: the healer's test.fixme() path; unmeasured
- sources/repos/microsoft__playwright.md: playwright-test-healer.agent.md; the non-interactive healer marks the test fixme with a comment when confident the test is correct (unmeasured)

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
- 2026-11-18 b142: Sources line from the Playwright repo study; statement unchanged
