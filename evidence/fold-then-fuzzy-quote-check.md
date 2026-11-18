---
name: Check judge quotes after folding punctuation, then by fuzzy match
kind: technique
attached_to:
  - {to: quote-bound-judgment, as: technique}
---
Every span a judge quotes must be found in the source, after folding curly quotes or by a fuzzy match at ratio 0.90. An unfound quote counts as fabrication and adds nothing to the score.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: LLMaJ/llmaj/evaluate/efficiency.py
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: second study of the repo: the span-marking judge must copy quotes word for word; an unlocated quote is recorded as a fabrication and contributes nothing

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-17 b131: Sources line from the agent-waste repo study
