---
name: Coding agents are limited by understanding code, not editing it
aliases: [code understanding bottleneck, lines edited as a difficulty proxy]
kind: principle
parent: null
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: give-the-located-target, type: supports, why: "if reading and understanding is the hard part, handing over where the edit goes removes much of the difficulty"}
---
A coding agent's difficulty tracks how much code it must read and understand more than how much it edits, so lines edited is a poor gauge of task difficulty. The measured link to failure is weak so far.

## Implementations
- notes/items/arxiv-org-abs-2610-10610.md: count Read and Analyze tool calls before the first edit, per run, as a cheap trace diagnostic from rules on tool names (the note's inference, unmeasured)
- notes/items/gh-multi-swe-bench-multi-swe-bench.md: the note judges that issue tasks in big repos such as svelte and material-ui measure repository navigation more than the capability under test (unmeasured)

## History
- 2026-11-16 b63: created from CABRA (Code Understanding is a Bottleneck for Coding Agents); no idea covered what makes a coding task hard for agents
- 2026-11-17 b68: refined with Multi-SWE-bench; statement unchanged
