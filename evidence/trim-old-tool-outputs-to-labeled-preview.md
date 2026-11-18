---
name: Trim old tool outputs to a labelled preview
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Before each model call, replace tool outputs older than the last 2 user turns and longer than 500 characters with a labelled 200-character preview; the recent turns stay whole.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/extensions/tool_output_trimmer.py, an optional extension (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
