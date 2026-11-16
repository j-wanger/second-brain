---
name: Constrained JSON decoding scored worst on reasoning tasks
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence-}
---
JSON-mode constrained decoding scored worst on reasoning tasks; one model in JSON-mode put the answer key before the reason key in 100% of Last Letter replies, answering with no reasoning.

## Sources
- notes/items/arxiv-org-abs-2408-02442.md: "Let Me Speak Freely?", Section 4.1; 2024 small or mid models; disputed by a matched-prompt rerun
- conflicts with: structured-output-rerun-equal-or-better

## History
- 2026-11-16 b32: created from "Let Me Speak Freely?"
