---
name: Parse a judge reply strictly; any gap is a typed error with a logged fallback
kind: technique
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: technique}
---
Parse a judge's reply as one JSON object keyed by question id, checked against each answer's type and option set; any gap raises a typed error, which yields an explicit fallback with a logged reason.

## Sources
- notes/items/gh-qybaihe-mu.md: src/providers/llm.ts and the decision engine

## History
- 2026-11-16 b38: created from mu
