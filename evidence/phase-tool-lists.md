---
name: "Switch the tool list by phase on the agent's hypothesis calls"
kind: technique
attached_to:
  - {to: consolidate-tools-by-task, as: technique}
---
Run the agent through phases (understand the bug, collect information, try fixes), each showing its own tool list; a phase changes when the agent calls a hypothesis tool, such as stating or discarding a hypothesis.

## Sources
- notes/items/arxiv-org-abs-2403-17134.md: Section III-C 4, Fig. 2; states.py and base.py

## History
- 2026-11-16 b58: created from RepairAgent (ICSE 2025)
