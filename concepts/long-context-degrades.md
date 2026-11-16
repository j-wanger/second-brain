---
name: More context lowers accuracy
aliases: [context rot]
kind: principle
parent: null
hubs:
  - {hub: context-window-limits, edge: used_for, part: "why not just put all history in the prompt", conditions: null, evidence: "LongMemEval: GPT-4o 0.924 with only evidence vs 0.640 with ~115k tokens; MemoryAgentBench: o4-mini multi-hop conflict 80 at 6K vs 14 at 32K", cost: null}
relations:
  - {to: distractor-probe, type: supports, why: "the probe measures this effect for one added item"}
  - {to: memory-trades-accuracy-for-cost, type: contrasts, why: "at moderate lengths full context still usually beats retrieval; degradation does not make retrieval more accurate"}
  - {to: keep-loaded-context-small, type: supports, why: "a reason, beyond token cost, to keep loaded context small"}
---
A model reads worse as irrelevant material around the evidence grows, even when everything fits in the window.

## Implementations
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval long-context GPT-4o fell about 30% from oracle to the S haystack
- notes/items/arxiv-org-abs-2507-05257.md: MemoryAgentBench multi-hop conflict resolution solvable at 6K, fails at 32K

## History
- 2026-11-15 b1: created from LongMemEval
- 2026-11-15 b1: refined with MemoryAgentBench; statement unchanged, adds that multi-step reasoning over the context degrades fastest
- 2026-11-15 s1: supports relation retargeted from small-always-loaded-layer to its new parent keep-loaded-context-small
