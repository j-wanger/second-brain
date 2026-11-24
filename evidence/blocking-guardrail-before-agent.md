---
name: Run the input guardrail before the agent, or accept spent work
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run a cheap input guardrail to completion before the agent starts, so rejected input spends no tokens and runs no tools; running it in parallel cuts latency, but the agent may have spent tokens and run tools before it trips.

## Sources
- sources/repos/openai__openai-agents-python.md: docs/guardrails.md; parallel is the default (unmeasured)
- sources/web/docs-nvidia-com-nemo-guardrails-v0-22-0-configure-guardrails-yaml-schema-guardra.md: speculative generation races input rails with the main LLM call; the stated cost is tokens generated and discarded for unsafe requests; tool side effects not discussed (unmeasured)
- sources/web/openai-github-io-openai-agents-python-guardrails.md: the published guardrails docs of the same SDK as the repo source above, so not independent of it; blocking mode suits cost and avoiding tool side effects (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
- 2026-11-24 b188: Sources line from NeMo Guardrails docs (speculative generation trade-off)
- 2026-11-24 b188: Sources line from the OpenAI Agents SDK guardrails docs page (same system as the repo source)
