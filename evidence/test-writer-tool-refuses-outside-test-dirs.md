---
name: The test-writing tool refuses paths outside the test directories
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
The tool the agent writes tests through refuses any output path outside the configured test directories.

## Sources
- notes/items/playwright-dev-docs-test-agents.md: generator_write_test path check; unmeasured
- sources/repos/microsoft__playwright.md: generatorTools.ts; the write tool resolves the path within the root and throws when it matches none of the test dirs (unmeasured)

## History
- 2026-11-16 b58: created from Playwright's test agents docs and code
- 2026-11-18 b142: Sources line from the Playwright repo study; statement unchanged
