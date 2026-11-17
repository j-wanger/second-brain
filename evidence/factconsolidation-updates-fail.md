---
name: Agents often failed to answer from the newer of two conflicting facts
kind: finding
attached_to:
  - {to: drop-stale-before-exposure, as: evidence+}
---
On FactConsolidation, best single-hop accuracy was 78 (GPT-5-mini, long context) and no method passed 28 on multi-hop; o4-mini scored 100 single-hop at 6K but 61 at 32K; MemGPT scored 28 single-hop and 3 multi-hop.

## Sources
- notes/items/gh-hust-ai-hyz-memoryagentbench.md: paper results as fetched; the query prompt states that larger serial numbers win, so it tests rule following inside one prompt

## History
- 2026-11-17 b81: created from the MemoryAgentBench repo
