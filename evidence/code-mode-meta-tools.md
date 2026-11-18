---
name: Replace tool schemas with list, inspect and run-code tools
kind: technique
attached_to:
  - {to: agent-writes-programs-over-tools, as: technique}
  - {to: keep-loaded-context-small, as: technique}
---
Replace all tool schemas with three meta-tools: list tools (first description line, at most 240 characters), inspect one tool's parameters, and run JavaScript that calls tools in a sandbox with no filesystem, shell or network.

## Sources
- sources/repos/aaif-goose__goose.md: code_execution.rs; the blog names the tools differently from the code; its token effect is code-mode-cut-tokens-one-task

## History
- 2026-11-17 b109: created from the goose repo study
- 2026-11-17 f-b109: attached as a technique of agent-writes-programs-over-tools (verifier b109, log 15573), keeping keep-loaded-context-small as a second attachment
