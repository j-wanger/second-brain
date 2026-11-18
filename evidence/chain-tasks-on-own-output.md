---
name: Chain tasks on the agent's own output to expose compounding shortcuts
kind: technique
attached_to:
  - {to: own-unchecked-output-compounds, as: technique}
---
Give follow-up tasks in sequence on the agent's own output from the previous one, so an early shortcut compounds and becomes visible, with no new grading machinery.

## Sources
- notes/items/arxiv-org-abs-2603-27745.md: NITR multi-step probes TASK1.md to TASK3.md

## History
- 2026-11-16 b26: created from NITR
- 2026-11-17 b130: Sources line from the Harbor repo study
- 2026-11-17 f-b130: Harbor Sources line removed (verifier b130, log 17971): Harbor's steps each carry their own verifier and aim at continuation and memory, so it supports the topic, not the statement; moved as an Implementations line to own-unchecked-output-compounds
