---
name: Cap each tool's output and save the overflow to a file
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
Cap tool output per tool (shell 30K characters, a failure's head-and-tail excerpt 10_000, search 10_000, a backstop 32_000); save overflow to a file and show a 2_000-character preview plus its path, else middle-truncate with a notice.

## Sources
- sources/repos/letta-ai__letta-code.md: src/tools/impl/truncation.ts (unmeasured)

## History
- 2026-11-18 b138: created from the Letta Code repo study; offload-large-results-to-file uses one threshold and also offloads human messages, this one sets a cap per tool
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): per-tool output caps with overflow file
