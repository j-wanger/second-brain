---
name: Model-selected context from a runtime call graph fixed the most flaky tests
kind: finding
attached_to:
  - {to: learn-the-context-policy, as: evidence+}
---
On 295 flaky tests with o1, fixes were 134 with test code only, 149 with static-graph breadth-first context, 157 with runtime-graph breadth-first, and 194 (65.8%) with model-selected traversal.

## Sources
- notes/items/arxiv-org-abs-2511-14002.md: Table II; one run per configuration, judged by reruns not developers; the text says 161 where the table says 157

## History
- 2026-11-17 b73: created from the FlakyGuard paper
