---
name: Trim old tool outputs to a labelled preview
status: dropped
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, replace tool outputs older than the last 2 user turns and longer than 500 characters with a labelled 200-character preview; the recent turns stay whole.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/extensions/tool_output_trimmer.py, an optional extension (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
- 2026-11-18 f-b146: dropped as a rival of clear-old-tool-results, which was checked and already holds placeholder and head-and-tail variants; Sources line moved there (verifier b146, log 19638)
