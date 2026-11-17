---
name: Grow the prompt one part at a time after each weak result
kind: technique
attached_to:
  - {to: keep-loaded-context-small, as: technique}
---
Start with a minimal prompt (the signature); after each weak result, push refined prompts that each add one part (usage snippets, doc comment, body, or the failing test plus its error), skip identical prompts, and record which refiner made each.

## Sources
- notes/items/arxiv-org-abs-2302-06527.md: generateTests.ts worklist and refiners; snippet matching by name is ambiguous

## History
- 2026-11-16 b54: created from TestPilot
