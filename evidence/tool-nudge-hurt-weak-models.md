---
merged_into: self-tooling-hurt-weak-models
name: The tool-making nudge hurt weak models
kind: finding
attached_to:
  - {to: write-tools-during-the-task, as: evidence-}
  - {to: select-changes-with-the-deployed-agent, as: evidence+}
---
The same per-step tool-creation nudge dropped a nano model from 44% to 14%, because it looped on tool creation, and a mini model from 60% to 58%, while stronger models gained 8 to 14 points.

## Sources
- notes/items/arxiv-org-abs-2511-13646.md: Live-SWE-agent Table 5 (GPT-5-Nano, GPT-5-Mini); same 50-problem single-sample design

## History
- 2026-11-16 b54: created from Live-SWE-agent
- 2026-11-16 m-b51: merged into self-tooling-hurt-weak-models (same Live-SWE-agent Table 5 finding, already created by b53 from the other note of the same paper)
