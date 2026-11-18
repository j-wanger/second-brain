---
name: Truncate old tool output and say how to get it back
aliases: [rerun marker]
kind: technique
attached_to:
  - {to: knowledge-moves-between-layers, as: technique}
---
Past a token budget, replace every tool output older than the last few turns with a marker telling the agent to re-run the tool if it needs the output again. The rerunnable call is the link left behind.

## Sources
- notes/items/jxnl-co-writing-2025-09-11-why-grep-beat-embeddings-in-our-swe-bench-agent-lesso.md: Augment's SWE-bench agent truncates all but the last three turns' outputs past 120,000 estimated tokens
- sources/repos/augmentcode__augment-swebench-agent.md: the agent's own code: past 120,000 tokens estimated as characters over 3, outputs and large inputs (edit payloads, thinking-tool thoughts) in all but the last 3 turns are blanked; unmeasured

## History
- 2026-11-16 b5: created from the grep-vs-embeddings post (Augment agent)
- 2026-11-17 b115: Sources line from the Augment SWE-bench agent repo; statement unchanged
