---
name: Take a note on each retrieved item before answering
aliases: [Chain-of-Note]
kind: process
io: {input: "retrieved items + question", operation: "write a short note per item (empty allowed)", output: "answer from the notes"}
state: proposed
hubs:
  - {hub: agent-memory, edge: used_for, part: "reading what was retrieved", conditions: null, evidence: "LongMemEval: Chain-of-Note with JSON items best; bad reading cost up to 10 points", cost: "one LLM call per retrieved item"}
  - {hub: na-na, edge: applies_to, part: "track T gene: notes on intent and interface before writing tests", conditions: null, evidence: "proposed", cost: "one prompt line"}
relations: []
---
Before answering from retrieved material, write a short note on each item, allowing "nothing relevant". How the agent reads matters as much as what it retrieves.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval reading step uses Chain-of-Note, one extra call per chunk

## History
- 2026-11-15 b1: created from LongMemEval
