---
name: Score retrieval on a fixture of real queries with their answers
aliases: [retrieval bench fixture]
kind: technique
attached_to:
  - {to: separate-retrieval-from-use, as: technique}
---
Pair real past queries each with the file that answers it, and report precision@k, recall, MRR and latency per retrieval backend, so retrieval is scored apart from what the agent does with it.

## Sources
- notes/items/gh-tobi-qmd.md: qmd bench; its README result (bm25 about 0.50, hybrid about 1.00) comes from the author's own 10-query fixture, one author writing queries and corpus, so not citable
- notes/items/entire-com-blog-improving-agentic-search-in-coding-agents.md: Entire's offline replay pulls real search queries from baseline traces and labels relevance by the files the agent opened next; that label favours the baseline
- notes/items/arxiv-org-abs-2606-11864.md: before adding an embedding arm to a notes store, write 20 to 30 real questions each listing the answering note IDs and score the existing BM25 by Recall@10; the embedder must beat it
- sources/repos/UCSB-NLP-Chang__Skill-Usage.md: eval_retrieval.py scores retrieved skills against a task-to-skill mapping by recall@k, precision@k and MRR; hybrid weights swept on it

## History
- 2026-11-16 b8: created from qmd
- 2026-11-16 b31: Sources line from Entire's agentic-search post
- 2026-11-16 b58: Sources line from CORE-Bench; statement unchanged
- 2026-11-17 b107: Sources line from the Skill-Usage repo
