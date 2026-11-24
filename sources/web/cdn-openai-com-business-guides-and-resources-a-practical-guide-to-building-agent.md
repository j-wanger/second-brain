---
url: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
title: "A practical guide to building agents"
publisher: "OpenAI"
published: "2025-04"
fetched: 2026-11-24
source_type: docs
area: agent-swarms
method: expansion research wave (review/lenses/expand/wave.json); every quote re-fetched verbatim by an independent checker; heading and scope claim-checked
---
Web source: A practical guide to building agents (OpenAI, 2025-04).

## Items

### 1. instance: OpenAI recommends maximizing one agent before splitting, and splitting on prompt branching or tool overlap rather than tool count: some agents handle more than 15 distinct tools while others struggle with fewer than 10 overlapping ones.
url: https://cdn.openai.com/business-guides-and-resources/a-practical-guide-to-building-agents.pdf
> Our general recommendation is to maximize a single agent’s capabilities first.
> The issue isn’t solely the number of tools, but their similarity or overlap.
> Some implementations successfully manage more than 15 well-defined, distinct tools while others struggle with fewer than 10 overlapping tools.
> Use multiple agents if improving tool clarity by providing descriptive names, clear parameters, and detailed descriptions doesn’t improve performance.
limits: Guidance from customer experience, no measurements published; text is on PDF page 16 (extract from PDF, not HTML).
decision: harness-engineering/5 (condition): States the trigger for adding agents: fix tool clarity first, split only when overlap persists; ties fan-out to consolidate-tools-by-task.
