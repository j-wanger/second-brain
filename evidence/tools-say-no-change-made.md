---
name: A tool that changed nothing says so
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Require tools to give informative output and error messages: a command that exits 0 when it changed nothing, such as sed with no match, misleads agents, so a tool says no change was made.

## Sources
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent tool-creation instructions and the paper's sed remark

## History
- 2026-11-16 b54: created from Live-SWE-agent
