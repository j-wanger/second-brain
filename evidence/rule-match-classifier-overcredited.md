---
name: An LLM classifier over-credited controls as enforcing rules
kind: finding
attached_to:
  - {to: check-the-scoring-instrument, as: evidence+}
---
An LLM classifier deciding whether a built-in control enforces a written rule had 0.35 precision, over-crediting when a command or path can be blocked but the rule's condition cannot.

## Sources
- notes/items/arxiv-org-abs-2608-23550.md: Table II; its prompt said to answer yes when unsure

## History
- 2026-11-16 b33: created from When Do Not Is Not Deny
