---
name: Rank definitions by a reference graph and show their signatures
kind: technique
attached_to:
  - {to: small-always-loaded-layer, as: technique}
---
Parse definitions and references with tag queries, draw edges from each referencing file to each defining file, rank definitions by personalized PageRank boosted toward files in the chat and mentioned names, and drop files already shown in full.

## Sources
- notes/items/aider-chat-2023-10-22-repomap-html.md: aider repomap.py get_ranked_tags; edge multipliers are hand-set with no stated provenance; unmeasured
- notes/items/aider-chat-2023-10-22-repomap-html.md: get_ranked_tags_map binary-searches how many top tags to render, accepting a map within 15% of a 1k-token default budget, multiplied by 8 when no files are in the chat
- notes/items/aider-chat-2023-10-22-repomap-html.md: rendering prints only definition lines and their enclosing scope headers with bodies elided, a file-by-file skeleton of signatures
- notes/items/gh-aider-ai-aider.md: repo study of repomap.py: tree-sitter tags, networkx pagerank with restart mass on chat files, named files and paths matching mentioned identifiers; no isolated ablation of the map

## History
- 2026-11-16 b54: created from aider's repository-map post
- 2026-11-17 b73: Sources line from the aider repo study
