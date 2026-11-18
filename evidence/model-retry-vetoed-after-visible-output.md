---
name: Never retry a model call after visible output
kind: technique
attached_to:
  - {to: retry-only-on-the-cause, as: technique}
---
Gate model-call retries by replay safety: never retry an abort or a failure that already streamed user-visible output, and fail closed by default on requests that depend on server-side conversation state.

## Sources
- sources/repos/openai__openai-agents-python.md: src/agents/run_internal/model_retry.py (unmeasured)
- sources/repos/ucr-riple__NITR.md: opencode_cli.py retries only explicit transient transport failures seen before any text or reasoning event

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
- 2026-11-18 b161: Sources line from the NITR repo note
