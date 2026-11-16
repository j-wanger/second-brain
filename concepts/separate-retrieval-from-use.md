---
name: Score finding separately from using
aliases: [retrieval recall vs answer accuracy]
kind: principle
parent: null
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "diagnosing why a context element had no effect", conditions: "needs labels for where the evidence is", evidence: "LongMemEval: bad reading cost up to 10 points with perfect retrieval", cost: "logging reads"}
relations:
  - {to: planted-ground-truth, type: borrows_from, why: "needs known evidence locations to score recall exactly"}
---
When an agent fails, check first whether it found the needed information and then whether it used it. "Never read" and "read and ignored" need different fixes.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval scores retrieval recall against labelled evidence sessions, then answer accuracy separately
- notes/items/arxiv-org-abs-2508-00031.md: GCC context reads are at the agent's discretion, so log whether CONTEXT was called; a run that never reads is a run without the element
- notes/items/arxiv-org-abs-2512-13564.md: memory survey asks to trace which memory items entered a run and influenced its output
- notes/items/arxiv-org-abs-2603-23231.md: PERMA: RAG retrieves the closest fragments (best BERT-F1) yet scores worse on tasks than memory systems that build a coherent picture
- notes/items/arxiv-org-abs-2604-14004.md: Memory Transfer Learning prompt makes the agent state which memory item it uses at each step, making use traceable
- child: probe-recognize-resist-act (use itself splits into knowing, resisting a false premise, acting)

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b2: refined with GCC; statement unchanged; adds the on-request case: an exposure the agent never calls must be logged or the result is uninterpretable
- 2026-11-15 b2: refined with the memory survey (trustworthy-memory traceability); statement unchanged
- 2026-11-15 b2: refined with PERMA; statement unchanged; retrieval fidelity and task success came apart across systems, not only within one
- 2026-11-15 b2: refined with Memory Transfer Learning; statement unchanged; agent-declared use as a cheap trace
- 2026-11-15 s1: project content moved to consumption layer
