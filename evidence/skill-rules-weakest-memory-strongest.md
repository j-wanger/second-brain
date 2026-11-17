---
name: Rules from skills were followed least, rules from memory files most
kind: finding
attached_to:
  - {to: rule-channel-changes-compliance, as: evidence+}
---
In a benchmark of coding agents obeying rules spread across system prompt, instruction files, skills, memory and tool schemas, compliance varied by the rule's source: skill rules were weakest and memory rules strongest.

## Sources
- notes/items/arxiv-org-abs-2601-10343.md: OctoBench results; model-generated checklist and model judge, never checked item by item against humans

## History
- 2026-11-17 b80: created from OctoBench
