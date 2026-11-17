---
name: Take a note on each retrieved item before answering
kind: technique
attached_to:
  - {to: reading-is-a-stage, as: technique}
aliases: [Chain-of-Note]
---
Before answering from retrieved material, write a short note on each item, allowing "nothing relevant". How the agent reads matters as much as what it retrieves.

## Sources
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval reading step uses Chain-of-Note, one extra call per chunk
- notes/items/gh-google-research-reasoning-bank.md: ReasoningBank's SWE-Bench agent is told to discuss, at each step, whether to use each memory item; not ablated (inferred)
- notes/items/gh-xiaowu0162-longmemeval.md: the repo's con mode writes a note per retrieved session, or empty, then answers from the notes; the README recommends it

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 s1: project content moved to consumption layer
- 2026-11-16 s2: moved from concepts/ to evidence/ as a technique attached to reading-is-a-stage (hub review v2, signed off); hub links and concept relations dropped
- 2026-11-16 b60: Sources line from the ReasoningBank repo study; statement unchanged
- 2026-11-17 b69: attached the LongMemEval repo
