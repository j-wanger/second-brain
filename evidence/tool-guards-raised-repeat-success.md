---
name: Tool guards raised pass^10 more than prompt reflection did
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On 22 tau-bench Airline tasks, guards checked before each tool call raised pass^1 from 0.45 to 0.685 and pass^10 from 0.227 to 0.50; prompt reflection reached 0.273 pass^10.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: Fig. 2; one domain, 22 tasks, no cost figures

## History
- 2026-11-16 b41: created from the ToolGuard paper
