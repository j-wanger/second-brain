---
name: Warm the language server and return reference hits with context lines
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Before an episode, open every source file in the language server so its lazy cross-file reference resolution is complete, and return each reference hit with two source lines either side, like grep -C.

## Sources
- sources/repos/Poytr1__lsp-vs-grep-token-study.md: harness/edit_harness.py warmup_references and tool_find_references_with_context

## History
- 2026-11-17 b102: created from the LSP-vs-grep repo study
- 2026-11-17 f-b102: moved from tool-output-states-its-limits to tool-interface-is-context (verifier b102, log 14687): the warmup makes the output complete; it does not make the output state a limit
