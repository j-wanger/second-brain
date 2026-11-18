---
name: Inject a memory summary and cap lookup steps
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Inject only a short memory summary into the prompt, point the agent to a searchable index for detail, and keep memory lookup to about 4-6 search steps before main work.

## Sources
- sources/repos/openai__codex.md: codex-rs/ext/memories/templates/memories/read_path.md (unmeasured)
- sources/repos/openai__openai-agents-python.md: docs/sandbox/memory.md and memory_read_prompt.md: a small memory_summary.md in the developer prompt, an index searched and per-run summaries opened only when needed (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Codex repo study
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
- 2026-11-18 f-b146: re-verify clause dropped from the codex Sources line; it is now a codex Implementations line on reverify-memory-by-drift-and-cost, since this technique's statement says nothing about re-verifying (verifier b146, log 19629)
