---
url: https://www.langchain.com/blog/benchmarking-multi-agent-architectures
title: "Benchmarking Multi-Agent Architectures"
publisher: "LangChain"
published: "2025-06-10"
fetched: 2026-11-24
source_type: engineering-blog
area: agent-swarms
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: Benchmarking Multi-Agent Architectures (LangChain, 2025-06-10).

## Items

### 1. finding: On tau-bench retail with gpt-4o, a single agent fell off sharply with two or more distractor domains; swarm slightly beat supervisor because the supervisor 'translates' sub-agent replies, and fixes including a forward_message tool gave nearly 50% supervisor gain.
url: https://www.langchain.com/blog/benchmarking-multi-agent-architectures
> We see that the single agent baseline falls off sharply when there are two or more distractor domains.
> We see that the swarm architecture slightly outperforms supervisor architecture across the board.
> Looking at the data, the drop in performance arises due to the “translation” the supervisor is doing.
> that yielded a nearly 50% increase in performance on this benchmark.
> Give the supervisor access to a `forward_message` tool.
limits: Vendor blog; one model (gpt-4o); 100 examples from one domain with synthetic distractor domains; no intervals.
decision: harness-engineering/5 (supports): Measured condition for splitting (many unrelated domains in one agent) and a mechanism: a relaying manager loses fidelity; let the specialist's answer pass through verbatim.
