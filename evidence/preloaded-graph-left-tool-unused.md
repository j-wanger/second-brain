---
name: A call-graph tool went unused while the graph sat in the prompt
kind: finding
attached_to:
  - {to: ablation-ladder, as: evidence+}
---
Across about 600 tool calls, a review agent never called its call-graph tool, because a flattened call graph already sat in the prompt; the tool's value was never tested.

## Sources
- notes/items/kodus-io-en-ai-code-review-recall.md: getCallers; the note's lesson: an on-request element is untested while the same content arrives at start

## History
- 2026-11-16 b39: created from the Kodus recall post
