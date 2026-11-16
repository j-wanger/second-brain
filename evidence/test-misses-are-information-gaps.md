---
name: Tests that pass but miss bugs mostly lack information
aliases: [ambiguous setup, tacit expected outcome]
kind: finding
attached_to:
  - {to: ask-before-acting-when-ambiguous, as: evidence+}
---
Of generated tests that passed but missed reference kills, 90-99% traced to an information gap: ambiguous setup over 50%, tacit expected outcomes up to 28%, hedged assertions about 10%.

## Sources
- notes/items/arxiv-org-abs-2610-36584.md: Req2Test-Bench Sec. 5.4, judged by a model or a person on 80 samples per configuration; directional only

## History
- 2026-11-16 b9: created from Req2Test-Bench
