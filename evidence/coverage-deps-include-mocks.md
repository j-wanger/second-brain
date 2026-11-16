---
name: Count mocked modules among a test's covered files
kind: technique
attached_to:
  - {to: bind-check-to-hash, as: technique}
---
Select tests by the files each one actually executed, read from coverage counters, not the import graph, and record mocked modules as dependencies, because a mocked module never executes.

## Sources
- notes/items/docs-datadoghq-com-tests-test-impact-analysis-setup-javascript.md: dd-trace-js reads Istanbul counters per test file; Jest records mocked files

## History
- 2026-11-16 b35: created from the Datadog Test Impact Analysis docs
