---
name: "Let the model only pick one predefined tool call"
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Action-selector: the model only maps a request to one predefined tool call, and tool output never returns to the model, so no read content can steer a later step.

## Sources
- notes/items/arxiv-org-abs-2506-08837.md: Section 3.1 pattern 1; qualitative, no measurements

## History
- 2026-11-16 b55: created, from the injection design-patterns paper note
