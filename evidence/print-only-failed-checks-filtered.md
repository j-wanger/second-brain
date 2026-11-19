---
name: Report only failed checks, with passing test lines dropped
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
The check runner an agent's stop hook calls prints only the checks that failed, and filters test output to failure lines (failures, expected and received values, summaries), dropping passing-test lines.

## Sources
- sources/repos/renovatebot__renovate.md: tools/check/tui.ts and test-filter.ts; whether the filter ever drops a needed line is unmeasured

## History
- 2026-11-18 b152: created from the Renovate repo study
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): check tool output filtered for the agent
