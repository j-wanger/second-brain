---
name: "Execution-grounded selection beat majority voting"
kind: finding
attached_to:
  - {to: coverage-then-selection, as: evidence+}
---
DeepSeek-R1-Distill-Qwen-32B reached 85.7% on LiveCodeBench with S*, against 75.8% for majority voting and 70.1% for self-debugging; single run, and the paper also prints 86.7%.

## Sources
- notes/items/arxiv-org-abs-2502-14382.md: Tables 1-3; no variance, no token cost

## History
- 2026-11-16 b55: created, from the S* paper note
