---
name: "Shell commands were nearly three quarters of coding-agent tool calls"
kind: finding
attached_to:
  - {to: judge-part-changes-by-whole-run, as: evidence+}
---
Across real Claude Code and Codex sessions, execute-command was 73.4% of tool calls, file write or edit 10.4%, file read or search 9.3%, agent or task 1.5% and web lookup 1.0%.

## Sources
- sources/repos/uw-syfi__TraceLab.md: artifacts/tool_calls/tool_category_distribution; depends on the authors' mapping of tool names into six categories

## History
- 2026-11-18 b162: created from the TraceLab repo study; a call-share measurement beside the other share findings
