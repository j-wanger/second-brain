---
name: Write memory only if a future session would act differently
kind: technique
attached_to:
  - {to: gate-writes-by-expected-lifespan, as: technique}
---
Make saving nothing the default for a memory writer: write an entry only if a future session would act differently, or better, because of it.

## Sources
- sources/repos/open-inspect__background-agents.md: packages/control-plane/src/memory/render.ts, a policy injected every session that also says to update an existing fact instead of adding a near-duplicate and labels stored memories as data, not operator instructions; the triggers are an explicit request, a correction, a confirmed non-obvious approach or a hard-won unrecorded fact (unmeasured)
- sources/repos/openai__codex.md: codex-rs/memories/write/templates/memories/stage_one_system.md: no-op is preferred; rollouts are treated as data and secrets redacted; user corrections outrank assistant text (unmeasured)
- sources/repos/openai__openai-agents-python.md: rollout_extraction_prompt.md: a minimum-signal gate; an outcome where only the assistant claims success counts as uncertain (unmeasured)

## History
- 2026-11-18 b146: created from the Open-Inspect repo study
- 2026-11-18 b146: Sources line from the OpenAI Codex repo study
- 2026-11-18 b146: Sources line from the OpenAI Agents SDK repo study
