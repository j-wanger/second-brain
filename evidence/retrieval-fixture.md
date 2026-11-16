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

## History
- 2026-11-16 b8: created from qmd
- 2026-11-16 b31: Sources line from Entire's agentic-search post
