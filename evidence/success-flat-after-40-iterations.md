---
name: Success flattened after about 40 iterations while failed runs churned
kind: finding
attached_to:
  - {to: limits-outside-the-agent, as: evidence+}
---
Agent success flattened after about 40 iterations, and failed runs spent 40% of steps on ineffective actions against 22% for solved runs, so steps past the plateau mostly buy churn.

## Sources
- notes/items/arxiv-org-abs-2604-11641.md: CodeTracer section 2; the step shares are pooled across tasks

## History
- 2026-11-16 b17: created from CodeTracer
