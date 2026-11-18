---
name: An advertised memory token cost counted only retrieved context
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
---
A memory system's advertised 2,298 tokens per question counted only retrieved context; its paper's logs show 6,045-6,669, so the reduction against full context (20,281 tokens) is 67.1-70.2%, not 88.7%.

## Sources
- sources/repos/dial481__locomo-audit.md: derived from the paper's logged totals, not re-measured

## History
- 2026-11-17 b121: created from the locomo-audit repo study
