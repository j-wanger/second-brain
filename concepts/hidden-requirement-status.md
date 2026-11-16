---
name: Score how each hidden requirement surfaced
aliases: [proactivity score, resolved / elicited / revealed, hidden intent]
kind: process
parent: planted-ground-truth
io: {input: "a short request + requirements left out of it", operation: "after each agent turn, mark each open requirement met unasked, drawn out by a targeted question, or revealed by the user (one per turn)", output: "a proactivity score apart from task completion"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "scoring whether an agent finds unstated needs, not just finishes", conditions: "needs a simulated user and judge; equal credit for asking and finding hides the cost of asking", evidence: "pi-Bench: Proactivity 43-67, Completeness 52-68 across 9 models; one model 61.6 vs 43.1; human disagreement 1.5% of statuses", cost: "a judge call per turn"}
  - {hub: agent-loop-control, edge: used_for, part: "whether the agent asks well before acting", conditions: null, evidence: "same", cost: null}
relations:
  - {to: count-feedback-rounds, type: overlaps, why: "shared: a simulated user corrects the agent turn by turn; differs: this scores which requirement surfaced and how, not the number of rounds"}
  - {to: ask-before-acting-when-ambiguous, type: supports, why: "measures whether the agent's questions draw out real gaps"}
---
The planted items are requirements left out of the request. Each is scored by how it surfaced: met unasked, drawn out by a targeted question, or told by the user. Finishing the work and finding unstated needs come apart.

## Implementations
- notes/items/arxiv-org-abs-2605-14678.md: pi-Bench hides intents per task; a simulated user checks each turn for resolved, then elicited, else reveals the first unmet one

## History
- 2026-11-15 b3: created from pi-Bench as a child of planted-ground-truth
