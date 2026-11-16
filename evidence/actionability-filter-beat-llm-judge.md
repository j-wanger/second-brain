---
name: A filter trained on acted-on labels helped; an LLM fact judge barely did
kind: finding
attached_to:
  - {to: checks-judged-by-action, as: evidence+}
---
A ModernBERT filter trained on about 50,000 past review comments, labelled by whether they led to a code change, added 15 to 20 points; an LLM factual-check judge had minimal effect and was expensive.

## Sources
- notes/items/arxiv-org-abs-2601-01129.md: RovoDev ablations; the filter needs tens of thousands of labelled outcomes

## History
- 2026-11-16 b32: created from RovoDev Code Reviewer
