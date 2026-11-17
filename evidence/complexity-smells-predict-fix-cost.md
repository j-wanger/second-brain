---
name: Complex methods and conditionals predicted agent fix cost; duplication did not
kind: finding
attached_to:
  - {to: code-structure-sets-agent-cost, as: evidence+}
---
Among code smells, Complex Method and Complex Conditional predicted the token cost of an agent fix pass; duplication did not.

## Sources
- notes/items/arxiv-org-abs-2610-21914.md: pre-registered study, 465 agent pull requests

## History
- 2026-11-16 b64: created from the pre-registered CodeHealth token-cost study
- 2026-11-17 f-b64: moved from passing-code-still-erodes to code-structure-sets-agent-cost (verifier b64, log 9902): which smells predict fix cost says nothing about passing code eroding
