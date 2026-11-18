---
name: Scope prompt-cache keys per conversation
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Derive the prompt-cache affinity key per conversation (session, task type, hashed file scope), not per run: caches match prefixes, unrelated task prompts share none, and one hot key gets rerouted (about 15 requests per minute at one provider).

## Sources
- sources/repos/alibaba__open-code-review.md: llm/sessionkey.go; key at most 64 characters
- sources/repos/openai__openai-agents-python.md: src/agents/run_internal/prompt_cache_key.py: one hashed key per conversation, session or group id, persisted for resume; with no grouping id the key lives only for the run (unmeasured)

## History
- 2026-11-17 b112: created from the open-code-review repo study
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
