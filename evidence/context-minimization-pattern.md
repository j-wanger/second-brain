---
name: "Drop a prompt from context once acted on"
kind: technique
attached_to:
  - {to: untrusted-input-cannot-choose-actions, as: technique}
---
Context-minimization: after a prompt has been acted on, remove it from context so it cannot steer later steps; a strong form also drops the model's own summary, or forces it into fields with no free text.

## Sources
- notes/items/arxiv-org-abs-2506-08837.md: Section 3.1 pattern 6, Section 4.9

## History
- 2026-11-16 b55: created, from the injection design-patterns paper note
