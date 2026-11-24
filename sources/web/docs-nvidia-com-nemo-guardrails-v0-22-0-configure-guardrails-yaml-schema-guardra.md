---
url: https://docs.nvidia.com/nemo/guardrails/v0.22.0/configure-guardrails/yaml-schema/guardrails-configuration.md
title: "Guardrails Configuration (Parallel Execution of Input and Output Rails; Speculative Generation)"
publisher: "NVIDIA NeMo Guardrails docs"
published: "v0.22.0 docs (undated; accessed 2026-11-24)"
fetched: 2026-11-24
source_type: docs
method: second-source wave 2 (review/second-source/wave2-result.json); quotes re-fetched verbatim by an independent checker; independence and claim checked
---
Web source: Guardrails Configuration (Parallel Execution of Input and Output Rails; Speculative Generation) (NVIDIA NeMo Guardrails docs, v0.22.0 docs (undated; accessed 2026-11-24)).

## Items

### 1. technique: NeMo Guardrails can run two or more independent input rails in parallel to improve latency. Speculative generation also starts the input rails and the main LLM call together; at an assumed 2% unsafe rate, it generates and discards tokens for those requests.
url: https://docs.nvidia.com/nemo/guardrails/v0.22.0/configure-guardrails/yaml-schema/guardrails-configuration.md
> You can configure input and output rails to run in parallel.
> This can improve latency and throughput.
> If you have two or more independent input or output rails without shared state dependencies.
> For CPU-bound rails; it might not improve performance and can introduce overhead.
> the input rails and the main LLM call start at the same time and race to completion
> The cost of this latency saving is that tokens for the 2% of unsafe requests will be generated and then discarded.
limits: These are documentation claims, not a measurement. The rails are safety checks rather than memory or skill questions. The page does not say that delay equals the slowest rail. Another NVIDIA page warns that mutating input rails race when run in parallel.
idea: send-pre-turn-questions-at-arrival (supports): The existing source is the qybaihe/mu repo, which sends memory, skill and capability questions at message arrival. This is NVIDIA's NeMo Guardrails, a separate team and system.
