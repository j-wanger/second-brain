---
name: A monitor reading reasoning caught far more hacks than one reading actions
aliases: [CoT vs action-only monitor]
kind: finding
attached_to:
  - {to: keep-detectors-out-of-the-objective, as: evidence+}
---
Before any optimization against it, a model monitor reading an agent's reasoning, tool calls and patches caught 95% of coding reward hacks; one reading only actions caught 60%.

## Sources
- notes/items/arxiv-org-abs-2503-11926.md: Table 1; ground truth was two systemic hacks found by string regexes only

## History
- 2026-11-16 b9: created from the CoT monitoring paper
