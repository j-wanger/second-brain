---
name: Run the input guardrail before the agent, or accept spent work
kind: technique
attached_to:
  - {to: guard-the-boundary-out-of-reach, as: technique}
---
Run a cheap input guardrail to completion before the agent starts, so rejected input spends no tokens and runs no tools; running it in parallel cuts latency, but the agent may have spent tokens and run tools before it trips.

## Sources
- sources/repos/openai__openai-agents-python.md: docs/guardrails.md; parallel is the default (unmeasured)

## History
- 2026-11-18 b146: created from the OpenAI Agents SDK repo study
