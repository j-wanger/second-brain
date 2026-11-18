---
name: Write the test from a journal of the actions the agent performed
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Give action tools an extra intent argument and journal each successful call's generated code under that intent; the agent reads the journal and writes the test from the actions it actually performed.

## Sources
- sources/repos/microsoft__playwright.md: testContext.ts generatorJournal.logStep and the generator agent prompt (generator_read_log, then generator_write_test); unmeasured

## History
- 2026-11-18 b142: created from the Playwright repo study
