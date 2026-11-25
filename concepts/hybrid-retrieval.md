---
name: "Combine keyword, semantic and entity search"
aliases: [hybrid retrieval, BM25 plus embeddings]
kind: pattern
parent: null
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: memory-index-retrieve-read, type: supports, why: a choice at the retrieve step}
---
Rank stored items by several signals at once (keyword match, embedding similarity, shared entities) rather than one, since each can miss what the others catch. Measure the combination: an added signal can also lower results.

## Implementations
- notes/items/arxiv-org-abs-2504-19413.md: Mem0 search fuses semantic similarity, BM25 over lemmatised text and an entity-match boost
- sources/repos/UCSB-NLP-Chang__Skill-Usage.md: skill search fuses BM25 and embedding ranks by reciprocal rank fusion (k = 60, weighted per source); the embedding score blends summary and content vectors
- bound: notes/items/jxnl-co-writing-2025-09-11-why-grep-beat-embeddings-in-our-swe-bench-agent-lesso.md: Augment's SWE-bench agent had no search tool, only grep and find through bash; on small repos a persistent agent finds the file anyway, so a better retriever need not raise the end score (claimed; embeddings said to pay on large codebases and prose; no retrieval numbers)
- bound: notes/items/forum-cursor-com-t-what-do-you-think-about-cursor-removing-the-codebase-indexing.md: Cursor staff turned down embedding search for grep because models search well with grep; the agent covers concept queries by searching several terms in parallel, listing directories and reading files (vendor claim, no figures; reverses its own 2025 result)
- bound: notes/items/sourcegraph-com-blog-why-coding-agents-fail-large-codebases.md: small codebase or localized fix: keyword search suffices
- bound: sources/repos/Poytr1__lsp-vs-grep-token-study.md: the study proposes routing to the language server only when a probe grep's hit density looks noisy, rather than always combining or choosing by language (router proposed, unmeasured)
- sources/repos/langchain-ai__langmem.md: the docs say recall should combine similarity with importance and recency-or-frequency strength, but the store manager ranks retrieved memories by search score alone (the case to avoid, unmeasured)
- notes/items/gh-tobi-qmd.md: qmd fuses keyword and vector results with RRF (k=60) and reranks the top 30 with a small model (unmeasured beyond the author's fixture)
- +8 more like these: notes/items/gh-kayba-ai-agentic-context-engine.md; notes/items/gh-mem0ai-mem0.md; notes/items/arxiv-org-abs-2608-21208.md; sources/repos/akitaonrails__ai-memory.md; sources/repos/getzep__graphiti.md; sources/repos/kayba-ai__agentic-context-engine.md; sources/repos/tigerless-labs__agent-memory.md; sources/repos/zilliztech__claude-context.md
- notes/items/gh-kayba-ai-agentic-context-engine.md: learned rules retrieved by fusing BM25 and embedding ranks with reciprocal rank fusion (k=60) plus a keyword-overlap bonus (unmeasured)
- notes/items/gh-mem0ai-mem0.md: over-fetch by embedding, drop below a similarity floor, add normalized BM25 and an entity boost damped for common entities, and return each signal's score (unmeasured)
- notes/items/arxiv-org-abs-2608-21208.md: keep one spec as semantic blocks (rules, dependencies, decisions, open questions) and give each agent the blocks its current object needs, picked by dependency links rather than text similarity (untested)
- sources/repos/akitaonrails__ai-memory.md: memory tier, kind and tags act as one bounded multiplier after fusion, not a separate retriever or override, so durable rules win close contests without hiding targeted history (unmeasured)
- sources/repos/getzep__graphiti.md: memory search fuses BM25 and embedding result lists by reciprocal rank and can expand breadth-first from the first results' source nodes (unmeasured)
- sources/repos/kayba-ai__agentic-context-engine.md: the repo study's skill_rendering.py fuses BM25 and embedding ranks (RRF_K = 60), adds 0.25 per matching keyword and returns the top 5 (unmeasured)
- sources/repos/tigerless-labs__agent-memory.md: BM25 and vector hits fused by reciprocal-rank fusion with k=60 and normalized to 0..1 relevance (unmeasured)
- sources/repos/zilliztech__claude-context.md: the code-search tool runs dense-vector and BM25 sparse search per query and merges them by reciprocal rank fusion (k=100) (unmeasured)

## History
- 2026-11-15 b1: created from Mem0
- 2026-11-16 s2: hub review v2 applied (signed off): hub memory-recall-misses
- 2026-11-16 b5: bounded with the grep-vs-embeddings post; statement unchanged; agent-driven keyword search may make ranking quality matter less on small corpora (unmeasured)
- 2026-11-16 b7: bounded with the Cursor forum thread on removing semantic indexing; statement unchanged; semantic-search-gain-on-large-repos attached
- 2026-11-16 b8: refined with qmd; statement unchanged; hybrid-stack-latency attached as a cost limit
- 2026-11-16 b30: agentic-hybrid-skill-search (evidence+) attached from the skills-in-the-wild benchmark; statement unchanged
- 2026-11-16 b30: lsp-gain-tracks-grep-false-positives and grep-beat-lsp-on-renames (evidence+) attached from the LSP-versus-grep study; statement unchanged
- 2026-11-16 b31: refined with the Agentic Context Engine repo; statement unchanged
- 2026-11-16 b40: refined with the mem0 repo; statement unchanged
- 2026-11-16 b50: refined with SWE Context Bench; statement unchanged
- 2026-11-16 f-b50: SWE Context Bench line removed (verifier b50, log 7509); statement unchanged
- 2026-11-16 b59: refined with the spec portability paper; statement unchanged
- 2026-11-16 b63: refined with Sourcegraph's large-codebase post; statement unchanged
- 2026-11-16 f-b59: arXiv 2608.21208 Implementations line removed (verifier b59, log 9073): selecting blocks by dependency links replaces text similarity with one structural signal rather than fusing several, so not an instance
- 2026-11-17 b81: refined with Cursor's semantic search posts; hindsight-ranked-trace-embeddings (technique) attached; statement unchanged
- 2026-11-17 f-b81: Cursor semantic-search line removed (verifier b81, log 12370): semantic-search-gain-on-large-repos already holds that result with this note's Sources line; statement unchanged
- 2026-11-17 b102: refined with the LSP-vs-grep repo study; statement unchanged
- 2026-11-17 f-b102: LSP-vs-grep line marked bound (verifier b102, log 14688): routing to one signal per query is not ranking by several at once; signed-off statement unchanged
- 2026-11-17 b107: Implementations line from the Skill-Usage repo; statement unchanged
- 2026-11-17 b110: semantic-code-search-halved-tokens-claim (evidence+) attached from the ECC repo study; statement unchanged
- 2026-11-17 b111: refined with the ai-memory repo study; statement unchanged
- 2026-11-17 b116: fuse-max-plus-weighted-min (technique) attached from the Basic Memory repo note; statement unchanged
- 2026-11-17 b116: retrieve-wide-then-rerank-top-k (technique) attached from the BEIR repo note; statement unchanged
- 2026-11-17 b127: refined; Implementations line from the Graphiti repo study; statement unchanged
- 2026-11-17 b132: rank-servers-then-tools (technique) attached from the LiveMCPBench repository; statement unchanged
- 2026-11-17 b134: refined with the Agentic Context Engine repo study; statement unchanged
- 2026-11-18 b137: refined with the langmem repo study; statement unchanged
- 2026-11-18 f-b134: kayba-ai__agentic-context-engine line removed (verifier b134, log 18444): the same skill_rendering fusion of the same repository is now an instance twice on one idea
- 2026-11-18 b159: Implementations line from the agent-memory repo study; statement unchanged
- 2026-11-18 b165: Implementations line from the claude-context repo study; statement unchanged
- 2026-11-16 p: owner accepted proposal hybrid-retrieval@b102; statement replaced
- 2026-11-22 s: first 8 Implementations lines chosen by scripts/showcase.py (one per source, measured first) and a +N more index added; no line text changed
- 2026-11-23 b177: best-retriever-flips-by-task-family, seven-retrievers-jointly-missed-few (evidence+), graph-expansion-lowered-bm25-recall (evidence-) and bm25-dense-fusion-traded-recall-for-mrr (mixed) attached from Agent Retrieval Bench; statement unchanged
- 2026-11-23 b177: rrf-of-reranker-and-first-pass-lowered-recall, hybrid-trailed-bare-vector-on-concepts (evidence-) and typed-links-beat-grep-on-multi-hop (evidence+) attached from gbrain; statement unchanged
- 2026-11-23 f-b177: rrf-of-reranker-and-first-pass-lowered-recall (evidence-) detached and moved to the technique position-aware-rerank-blend (verifier b177, log 23115): a reranker reading first-pass candidates is not an independent signal of the kind this idea names; statement unchanged
- 2026-11-23 b181: lesson-recall-gap-in-paraphrase-class attached as evidence+ from the KiroCrew repo study; statement unchanged
- 2026-11-25 b191: statement reworded to the accepted proposal hybrid-retrieval@b177 (owner answer rerank-blend-not-a-signal = a, with the two remaining findings): an added signal can also lower results
