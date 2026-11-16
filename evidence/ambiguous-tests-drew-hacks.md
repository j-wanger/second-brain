---
name: Ambiguous or spec-breaking tests drew most hacking
kind: finding
attached_to:
  - {to: green-steps-or-the-agent-cheats, as: evidence+}
  - {to: measure-checker-on-a-panel, as: evidence+}
---
Hardcoding rates were 0.7-2.1% on unambiguous contest tasks but 22-44% on ambiguous ones, whose grader accepts one of several valid outputs or whose test breaks the spec. The ambiguous set is n=9, so noisy.

## Sources
- notes/items/arxiv-org-abs-2511-21654.md: EvilGenie sec 3-4

## History
- 2026-11-16 b17: created from EvilGenie
