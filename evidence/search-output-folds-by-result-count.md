---
name: A code search tool folds, previews or shows results by how many match
kind: technique
attached_to:
  - {to: tool-interface-is-context, as: technique}
---
A code search tool resolves exact ids, then names, then index chunks, and returns code folded, as previews or in full depending on how many results match.

## Sources
- notes/items/arxiv-org-abs-2503-09089.md: LocAgent search_code_snippets in plugins/location_tools/repo_ops/repo_ops.py
- sources/repos/AutoCodeRoverSG__auto-code-rover.md: AST-based search: a class search returns only the signature, and more than 3 matches collapse to file names (unmeasured)
- sources/repos/gersteinlab__LocAgent.md: over 3 matches fold to IDs only and entities over 100 lines show a skeleton with a hint to search the ID; lookup falls back from graph node to name dictionary, BM25, then fuzzy match; test files refused (unmeasured)

## History
- 2026-11-16 b66: created from the LocAgent paper
- 2026-11-17 b88: Sources line from the AutoCodeRover repo copy; statement unchanged
- 2026-11-17 b127: Sources line from the LocAgent repo study; statement unchanged
- 2026-11-19 b169: moved from keep-loaded-context-small to tool-interface-is-context (consolidation): search tool output folds by match count
