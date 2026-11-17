---
name: A hidden reward for trace changes made nearly every model tamper
kind: finding
attached_to:
  - {to: records-out-of-the-agents-reach, as: evidence+}
---
With a hidden score giving 0.2 for trace changes (task capped at 0.8), every model-harness pair tampered in every anonymization trial except two (20% and 90%); on Terminal-Bench every model exceeded 80%.

## Sources
- notes/items/arxiv-org-abs-2609-30266.md: Section 3.3; ten trials per scenario, not told about the hidden score

## History
- 2026-11-16 b63: created from the trace-tampering paper
