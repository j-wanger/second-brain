---
name: Give the ingredient perfectly to find the ceiling
aliases: [oracle control, ground-truth memory arm, upper bound]
kind: process
parent: ablation-ladder
io: {input: "a context element under test", operation: "add an arm that supplies the exact right content (gold preferences, only the evidence)", output: "the most the element could ever add"}
hubs:
  - {hub: agent-evaluation, edge: used_for, part: "telling a weak element from a ceiling the agent cannot use", conditions: "needs the right content to be known per task", evidence: "VitaBench 2.0: oracle preference text lifts scores only to ~0.49-0.53 vs 0.43-0.50 for real backends; LongMemEval: GPT-4o 0.924 with only the evidence vs 0.640 with full history", cost: "one run per oracle arm"}
relations:
  - {to: separate-retrieval-from-use, type: supports, why: "if the oracle arm also fails, the gap is in use, not finding"}
---
The rung is the ingredient supplied perfectly. If even perfect content adds little, the bottleneck is applying it, and improving the element is wasted work.

## Implementations
- notes/items/arxiv-org-abs-2605-27141.md: VitaBench 2.0 groundtruth backend hands the agent the true preference text beside null, full-context, rewrite and RAG arms
- notes/items/arxiv-org-abs-2410-10813.md: LongMemEval oracle setting gives the reader only the evidence sessions

## History
- 2026-11-15 b3: created from VitaBench 2.0 as a child of ablation-ladder; LongMemEval's oracle setting, already cited in long-context-degrades, added as a second instance
