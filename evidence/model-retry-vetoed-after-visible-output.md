---
name: Never retry a model call after visible output
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Gate model-call retries by replay safety: never retry an abort or a failure that already streamed user-visible output, and fail closed by default on requests that depend on server-side conversation state.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/run_internal/model_retry.py (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
