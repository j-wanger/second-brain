---
repo: JunjieChen0__SimGlot
lens: measure
docs_read: [vendor/tau-bench/README.md]
---
## Items

### finding: On tau-bench airline with gpt-4o, native tool-calling beat text-action strategies: Pass^1 0.420 (TC) vs 0.365 (Act) vs 0.325 (ReAct), though ReAct overtook Act from Pass^2 (0.233 vs 0.217)
file: `vendor/tau-bench/README.md`
> | [TC (gpt-4o)](https://platform.openai.com/docs/guides/function-calling)     | 0.420     | 0.273     | 0.220     | 0.200     |
file: `vendor/tau-bench/README.md`
> | [Act](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.365 | 0.217 | 0.160 | 0.140     |
> | [ReAct](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.325 | 0.233 | 0.185 | 0.160     |
limits: airline domain only (Act and ReAct are "??" for retail); one agent model (gpt-4o) with a gpt-4o user simulator by default; vendored copy whose README warns the airline and retail tasks are outdated and superseded by τ³-bench; trial counts not stated in the README.

### finding: Agent reliability decays across repeated trials on tau-bench: the best airline agent (claude-3-5-sonnet-20241022) falls from Pass^1 0.460 to Pass^4 0.225, and in retail from 0.692 to 0.462
file: `vendor/tau-bench/README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.460**     | **0.326**     | **0.263**     | **0.225**     |
file: `vendor/tau-bench/README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.692**     | **0.576**     | **0.509**     | **0.462**     |
file: `vendor/tau-bench/README.md`
> **⚠️ WARNING: The tasks in this repo are not updated.** This repository contains outdated versions of the airline and retail tasks. Please use [τ³-bench](https://github.com/sierra-research/tau2-bench) for the latest fixed tasks and new domains.
limits: leaderboard of 2024 models on outdated (since fixed) airline and retail tasks; tool-calling strategy; LLM user simulator; the README does not define Pass^k or state trial counts; vendored upstream data, not measured by SimGlot.
