---
name: Scope prompt-cache keys per conversation
kind: technique
attached_to:
  - {to: stable-prefix-for-cache, as: technique}
---
Derive the prompt-cache affinity key per conversation (session, task type, hashed file scope), not per run: caches match prefixes, unrelated task prompts share none, and one hot key gets rerouted (about 15 requests per minute at one provider).

## Sources
- sources/repos/alibaba__open-code-review.md: llm/sessionkey.go; key at most 64 characters

## History
- 2026-11-17 b112: created from the open-code-review repo study
