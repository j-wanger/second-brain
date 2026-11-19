---
name: A semantic code-search tool cut tokens and calls at equal localization
kind: finding
attached_to:
  - {to: agent-search-over-memory-backend, as: mixed}
---
Adding a hybrid semantic code-search tool to a read, grep and edit agent cut average tokens from 73,373 to 44,449 (-39.4%) and tool calls from 8.3 to 5.3, while file-localization F1 stayed at 0.40.

## Sources
- sources/repos/zilliztech__claude-context.md: evaluation/README.md, vendor-run; 30 SWE-bench Verified instances with two edited files, GPT-4o-mini only, 3 runs per method; quality not improved

## History
- 2026-11-18 b165: created from the claude-context repo study
- 2026-11-18 f-b165: re-attached from hybrid-retrieval to keep-loaded-context-small (verifier b165, log 21836): a token and call cut at equal localization, with no single-signal arm, so no evidence that several ranking signals catch more
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): tool set with vs without a search tool
- 2026-11-19 f-b169: verifier b169 (log 22813): unclear settled by reading sources/repos/zilliztech__claude-context.md: the arms are an indexed search backend against plain grep and read by the same agent, the comparison agent-search-over-memory-backend names; moved there as mixed (localization F1 unchanged, tokens and calls fell)
