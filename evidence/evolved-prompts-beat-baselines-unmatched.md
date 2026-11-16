---
name: Evolved prompts beat baselines that ran on another model
kind: finding
attached_to:
  - {to: search-from-an-archive, as: evidence+}
---
Zero-shot, evolved prompts scored 83.9 on GSM8K against 80.2 for a prior optimizer and 89 on ETHOS against 80 for a hand prompt, but some baselines came from another model's paper. The best GSM8K prompt was "SOLUTION".

## Sources
- notes/items/arxiv-org-abs-2309-16797.md: Promptbreeder Table 1, PaLM 2-L against baselines from a text-davinci-003 paper

## History
- 2026-11-16 b29: created from Promptbreeder
