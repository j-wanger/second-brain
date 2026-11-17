---
name: Map each message to one symbol and build a directly-follows graph
kind: technique
attached_to:
  - {to: failure-prediction-needs-outcome-labels, as: technique}
---
Map each message to one symbol: tool name, action tag, a code block's first command token mapped to a category, else role plus content type. Build a prefix tree, merge nodes by last activity and drop transitions seen once.

## Sources
- notes/items/arxiv-org-abs-2608-23670.md: paper Sec. 3.2-3.3; raw bash first tokens give hundreds of symbols, so a category map is needed

## History
- 2026-11-17 b75: created from the agent-trace automata paper
