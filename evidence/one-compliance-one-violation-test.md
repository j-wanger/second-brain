---
name: Test each atomic rule check with one compliance and one violation example
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
Generate one check per atomic rule, and test each with one example it must accept and one it must reject.

## Sources
- notes/items/arxiv-org-abs-2507-16459.md: gen_py/tool_guard_generator.py; the note adds that this caps guard tests at about two per rule

## History
- 2026-11-16 b41: created from the ToolGuard paper
