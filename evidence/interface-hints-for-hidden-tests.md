---
name: Give the solver the signatures the hidden tests call
kind: technique
attached_to:
  - {to: measure-checker-on-a-panel, as: technique}
---
List for the solver only the new or changed signatures that the hidden tests call directly, so tests do not judge names it would have to guess.

## Sources
- notes/items/arxiv-org-abs-2602-23866.md: SWE-rebench V2 interface hints target implicit naming; no ablation of the hints

## History
- 2026-11-16 b17: created from SWE-rebench V2
