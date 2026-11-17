---
name: Replace tool schemas with list, inspect and run-code tools
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Replace all tool schemas with three meta-tools: list tools (first description line, at most 240 characters), inspect one tool's parameters, and run JavaScript that calls tools in a sandbox with no filesystem, shell or network.

## Sources
- sources/repos/aaif-goose__goose.md: code_execution.rs; the blog names the tools differently from the code; its token effect is code-mode-cut-tokens-one-task

## History
- 2026-11-17 b109: created from the goose repo study
