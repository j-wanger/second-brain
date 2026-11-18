---
name: Middle-truncate tool output and state its size
kind: technique
attached_to:
  - {to: tool-output-states-its-limits, as: technique}
---
Cut oversized tool output in the middle under a byte or token budget, keeping its start and end, and state its size: the total line count plus the original or removed token count.

## Sources
- sources/repos/openai__codex.md: codex-rs/utils/output-truncation/src/lib.rs (unmeasured)
- sources/repos/openai__openai-agents-python.md: src/agents/sandbox/util/token_truncation.py: about 4 bytes per token, a removed-token count in the middle and the total line count first (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Codex repo study
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
