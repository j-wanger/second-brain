---
name: With decision ids before analysis, the model could not take a choice back
kind: finding
attached_to:
  - {to: answers-code-reads-go-through-typed-tools, as: evidence+}
---
In replayed sessions of a structured verdict tool whose schema put decision ids before the analysis field, the model could not take back a choice it had made; the schema now puts analysis first.

## Sources
- notes/items/gh-alibaba-open-code-review.md: code comment in agent.go; observed in replays, no counts

## History
- 2026-11-16 b36: created from the ocr repo
