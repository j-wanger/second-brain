---
name: "A test runner that detects an agent prints only what failed"
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
When the test runner detects it runs inside a coding agent, default to a reporter printing only failed tests and their errors, silence passing tests' logs, drop the summary and watch mode, and hide fully covered files from coverage text.

## Sources
- sources/repos/vitest-dev__vitest.md: packages/vitest defaults.ts, reporters/minimal.ts and resolveConfig.ts (unmeasured here; agent-env-flag-shrank-reporter measures one such reporter)

## History
- 2026-11-18 b162: created from the Vitest repo study; the tool, not the agent, keeps passing output out of context
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): test runner output shaped when an agent reads it
