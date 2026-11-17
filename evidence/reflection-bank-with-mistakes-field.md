---
name: Reflection writes perspective, experience and mistakes, then edits a bank
kind: technique
attached_to:
  - {to: verbal-reflection-on-failure, as: technique}
---
After each labelled case, compare prediction with gold and write perspective, experience and mistakes (failures only) fields; an LLM applies insert, modify or delete to the bank. Retrieval mixes BM25 and dense scores 0.5/0.5, top 10 reranked to 3.

## Sources
- notes/items/arxiv-org-abs-2610-39417.md: ExLabel section 3.1, knowledge_base.py; bank depends on completion order under concurrency; banks not released
- sources/repos/ZJU-CTAG__ExLabel.md: repo code: success or failure reflection prompts by gold match, insert, modify or delete operations on the bank, keys abstracted by an LLM, BM25 and cosine each max-normalised before the 0.5/0.5 mix

## History
- 2026-11-17 b75: created from ExLabel
- 2026-11-17 b109: Sources line from the ExLabel repo study
