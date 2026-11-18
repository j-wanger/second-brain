---
name: Exact quote matching overstated judge fabrication about tenfold
kind: finding
attached_to:
  - {to: quote-bound-judgment, as: evidence+}
---
Exact matching of a judge's quotes showed 2.12% fabrication, mostly tidied punctuation; after folding and fuzzy matching the real rate was 0.18%.

## Sources
- notes/items/arxiv-org-abs-2611-07238.md: quote check over the waste judge's spans
- sources/repos/huiminzeng__How_Do_AI_Agents_Waste_Your_Money.md: efficiency.py comment: 2.12% at exact match, rising 0.7% to 5.6% with length, 84% tidied punctuation and whitespace, real rate 0.18%; 0.90 threshold gave 1.1% false accept

## History
- 2026-11-16 b20: created from the token-waste paper
- 2026-11-17 b131: Sources line from the agent-waste repo study
