---
url: https://openai.github.io/openai-agents-python/guardrails/
title: "Guardrails - OpenAI Agents SDK"
publisher: "OpenAI (Agents SDK docs)"
published: "undated docs (accessed 2026-11-24)"
fetched: 2026-11-24
source_type: docs
method: second-source wave 2 (review/second-source/wave2-result.json); quotes re-fetched verbatim by an independent checker; independence and claim checked
---
Web source: Guardrails - OpenAI Agents SDK (OpenAI (Agents SDK docs), undated docs (accessed 2026-11-24)).

## Items

### 1. technique: The OpenAI Agents SDK runs input guardrails in parallel with the agent by default, which gives the best latency. A blocking mode instead finishes the guardrail first, so a tripped check never spends tokens or runs tools.
url: https://openai.github.io/openai-agents-python/guardrails/
> This provides the best latency since both start at the same time.
> the agent may have already consumed tokens and executed tools before being cancelled.
> The guardrail runs and completes before the agent starts.
> This is ideal for cost optimization and when you want to avoid potential side effects from tool calls.
limits: Here the pre-turn check runs alongside the agent itself, not only alongside other pre-turn questions. The docs state the trade-off: parallel mode can waste tokens and trigger tool side effects. Nothing is measured.
idea: send-pre-turn-questions-at-arrival (condition): The existing source is the qybaihe/mu repo. This is OpenAI's Agents SDK, a separate team and framework.
