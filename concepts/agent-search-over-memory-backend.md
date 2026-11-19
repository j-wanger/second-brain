---
name: How the agent searches can matter more than the memory store behind it
aliases: [agent-driven retrieval, backend matters less]
kind: principle
parent: memory-index-retrieve-read
theme: agent-memory
hubs:
  - {hub: memory-recall-misses, role: primary}
relations:
  - {to: reading-is-a-stage, type: supports, why: "both place the gain in what the agent does with the store, not in the store"}
---
Applied to retrieve: how the agent runs it (writing its own queries, searching until it can answer) can matter more than the store behind it: graph, vector or files. Compare designs with plain search by the same agent.

## Implementations
- notes/items/letta-com-blog-benchmarking-ai-agent-memory.md: the note infers the gain comes from an iterative, agent-written query loop rather than single-shot retrieval (inferred, not separately measured)
- notes/items/newsletter-pragmaticengineer-com-p-building-claude-code-with-boris-cherny.md: Claude Code's model-driven glob, grep and file reads, with no index, beat off-the-shelf retrieval over an indexed codebase by internal vibes and some internal benchmarks, at a latency and token cost (unmeasured)
- sources/repos/EuniAI__ContextBench.md: one multi-agent system routes all context gathering through a single retrieval agent that turns queries into graph queries and refines and retries for 2-4 loops when context is insufficient (unmeasured)
- sources/repos/QuantaAlpha__MemGovern.md: the task prompt makes memory search optional and agent-run: split multi-aspect problems into focused queries, rewrite noisy ones, follow up on terms from hits, stop at diminishing returns (unmeasured)
- sources/repos/ZJU-ACES-ISE__greprag.md: the README says model-written grep, with no index, matched graph-based retrieval for code completion because its fragments are lexically precise and near the completion site; it names noisy common keywords and truncation fragmentation as limits (unmeasured in the repo)
- sources/repos/tobi__qmd.md: the skill tells the calling agent to write its own sub-queries, as a better expander than the built-in model since it knows the goal and nearby-but-wrong concepts (unmeasured)

## History
- 2026-11-16 b61: created from Letta's LoCoMo benchmarking post; no idea covered backend versus agent query loop
- 2026-11-16 b61: refined with the Pragmatic Engineer interview on building Claude Code; statement unchanged
- 2026-11-16 b63: agentic-pack-beat-rerank-rag (evidence+) attached from the progressive-disclosure paper; statement unchanged
- 2026-11-16 b63: agents-favour-read-and-keyword-search (evidence+) attached from Sourcegraph's large-codebase post; statement unchanged
- 2026-11-16 f-b61: first Letta Implementations line removed (verifier b61, log 9373): it restated the measured claim already stored as file-search-agent-locomo-74; statement unchanged
- 2026-11-17 b72: agentic-card-search-beat-one-shot-rag (evidence+) attached from MemGovern; statement unchanged
- 2026-11-17 b92: refined with the ContextBench repo study; statement unchanged
- 2026-11-17 b103: refined with the MemGovern repo study; statement unchanged
- 2026-11-17 b109: refined with the GrepRAG repo study; model-writes-parallel-grep-commands and distill-query-writer-to-small-model attached; statement unchanged
- 2026-11-18 b147: code-graph-listed-callers-found-no-more attached from the OpenQodex repo study; statement unchanged
- 2026-11-18 b160: Implementations line from the qmd repo study; statement unchanged
