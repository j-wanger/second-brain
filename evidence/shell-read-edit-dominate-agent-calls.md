---
name: Shell, read and edit made up most real agent tool calls
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Of 2,028,951 tool calls in real coding-agent sessions, shell calls were the largest group (bash 15.7%, file commands 12.3%, git 10.5%), then read 14.7%, edit 14.0% and grep 7.7%; MCP tools were 1.4%.

## Sources
- sources/repos/SALT-NLP__SWE-chat.md: categories from the repo's own mapping of tool names and first shell words; mixed agent harnesses

## History
- 2026-11-17 b103: created from the SWE-chat repo study
- 2026-11-17 f-b103: moved from small-always-loaded-layer to judge-part-changes-by-whole-run, beside the other call- and time-share findings (verifier b103, log 14917): small-always-loaded-layer makes no claim about tool frequency
