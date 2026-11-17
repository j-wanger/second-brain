---
name: Runtime checking of tool-ordering rules raised conformance and utility
kind: finding
attached_to:
  - {to: enforce-advice-at-action-points, as: evidence+}
---
On tau-bench (165 tasks plus 34 adversarial), checking each tool call against the policy raised conformance from 77.4% to 100% for Sonnet 4.5 and 83.7% to 100% for GPT-5; utility rose 3-5 points; Qwen3-32B wall time rose 44%.

## Sources
- notes/items/arxiv-org-abs-2512-23738.md: Agent-C sec. 7; traces were scored against the same encoded policy, so 100% shows the spec was enforced, not that it was right (inferred)

## History
- 2026-11-17 b74: created from Agent-C
