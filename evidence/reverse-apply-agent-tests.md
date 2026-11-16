---
name: Reverse-apply an agent's test changes to see what they added
kind: technique
attached_to:
  - {to: ablation-ladder, as: technique}
---
To isolate what an agent's own tests contribute, reverse-apply the test-only part of its patch, rerun the suite, and take the coverage difference.

## Sources
- notes/items/arxiv-org-abs-2607-18057.md: git apply -R on the test-only patch (java-patch-test-patch-reverse.py)

## History
- 2026-11-16 b13: created from the agentic PR coverage study
