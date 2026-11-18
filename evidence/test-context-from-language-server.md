---
name: Gather a test file's context with a language server, then let a model pick the target
kind: technique
attached_to:
  - {to: assemble-one-shot-prompt-by-part, as: technique}
---
For each test file, gather its direct context files through tree-sitter captures and a language server; a model call then says whether it is a unit test and which context file is the one under test; the rest become context.

## Sources
- sources/repos/qodo-ai__qodo-cover.md: lsp_logic/utils/utils_context.py and analyze_test_against_context.toml; whole-repo mode; unmeasured

## History
- 2026-11-18 b150: created from the Qodo Cover repo study
