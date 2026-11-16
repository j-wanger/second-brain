---
name: Check judge quotes after folding punctuation, then by fuzzy match
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Every span a judge quotes must be found in the source, after folding curly quotes or by a fuzzy match at ratio 0.90. An unfound quote counts as fabrication and adds nothing to the score.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: LLMaJ/llmaj/evaluate/efficiency.py

## History
- 2026-11-16 b20: created from the token-waste paper
