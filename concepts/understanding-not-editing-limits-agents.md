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
For tool-using coding agents, understanding code, not editing it, is the hard part: lines edited is a poor gauge of difficulty, and size alone is often scripted around. The measured link to failure is weak so far.

## Implementations
- notes/items/arxiv-org-abs-2610-10610.md: count Read and Analyze tool calls before the first edit, per run, as a cheap trace diagnostic from rules on tool names (the note's inference, unmeasured)

## History
- 2026-11-16 b63: created from CABRA (Code Understanding is a Bottleneck for Coding Agents); no idea covered what makes a coding task hard for agents
- 2026-11-17 f-b63: statement reworded (verifier b63, logs 9798, 9799): 'difficulty tracks how much code it must read' is contradicted by the source's main result (tool-using agents scripted around size); now says understanding is the hard part and size alone is often scripted around, so agents-script-around-code-size stays evidence+ and needs no evidence-
