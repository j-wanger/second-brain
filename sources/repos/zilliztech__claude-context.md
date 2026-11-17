---
repo: zilliztech__claude-context
url: https://github.com/zilliztech/claude-context
commit: 6fc318b4e3ce58e2898b00a9c3538ead9e24dee5
studied: 2026-11-16
files_read: [README.md, AGENTS.md, evaluation/README.md, evaluation/case_study/README.md, evaluation/case_study/django_14170/README.md, evaluation/case_study/pydata_xarray_6938/README.md, evaluation/retrieval/base.py, docs/dive-deep/asynchronous-indexing-workflow.md, packages/mcp/src/index.ts, packages/mcp/src/handlers.ts, packages/mcp/src/utils.ts, packages/core/src/context.ts, packages/core/src/splitter/ast-splitter.ts, packages/core/src/sync/synchronizer.ts, packages/core/src/sync/merkle.ts]
---
An MCP server that gives coding agents hybrid (dense + BM25) semantic search over a codebase indexed into Milvus, as an alternative to grep-and-read exploration; includes a small SWE-bench-based evaluation against a grep-only agent.

## Items

### 1. finding: Adding a semantic code-search MCP tool to a read/grep/edit ReAct agent cut average tokens from 73,373 to 44,449 (-39.4%) and tool calls from 8.3 to 5.3 (-36.3%) at equal F1 (0.40 vs 0.40) for file localization.
file: `evaluation/README.md`
> | **Average F1-Score** | 0.40 | 0.40 | Comparable |
> | **Average Token Usage** | 73,373 | 44,449 | **-39.4%** |
> | **Average Tool Calls** | 8.3 | 5.3 | **-36.3%** |
file: `evaluation/README.md`
> We selected 30 instances from Princeton NLP's [SWE-bench_Verified](https://openai.com/index/introducing-swe-bench-verified/) dataset, filtering for 15-60 minute difficulty problems with exactly 2 file modifications. This subset represents typical coding tasks and enables quick validation. The dataset generation is implemented in [`generate_subset_json.py`](./generate_subset_json.py).
>
> We chose [GPT-4o-mini](https://platform.openai.com/docs/models/gpt-4o-mini) as the default model for cost-effective considerations.
>
> We ran each method 3 times independently, giving us 6 total runs for statistical reliability.
limits: 30 SWE-bench_Verified instances (15-60 min, exactly 2 files modified); GPT-4o-mini only; 3 runs per method; tested on claude-context-mcp@0.1.0; vendor-run; source notes "exact numerical results may vary between runs". Quality was not improved (F1 equal); the README's "better retrieval" under limited context is an inference, not measured.

### 2. finding: In one Django case study, the grep-only agent spent 130,819 tokens and 8 tool calls (one directory_tree call returned ~50k tokens) and hit 0% of target files, versus 9,036 tokens, 3 calls and a 50% hit with semantic search.
file: `evaluation/case_study/django_14170/README.md`
> | **Token Usage** | 9,036 | 130,819 | **93% less** |
> | **Tool Calls** | 3 | 8 | **62% fewer** |
> | **Success Rate** | 50% hit | 0% hit | **Much better** |
file: `evaluation/case_study/django_14170/README.md`
>    Result: Retrieved 3000+ lines of directory structure (~50k tokens)
limits: single hand-picked instance (django_14170) from the run above; GPT-4o-mini; vendor-selected case study.

### 3. technique: Search tool output is bounded: results capped at 50, each snippet truncated to 5000 characters, and each hit returned as file path plus line range so the agent can read more on demand.
file: `packages/mcp/src/handlers.ts`
>                 Math.min(resultLimit, 50),
file: `packages/mcp/src/handlers.ts`
>                 const location = `${result.relativePath}:${result.startLine}-${result.endLine}`;
>                 const context = truncateContent(result.content, 5000);

### 4. technique: Hybrid retrieval for code: each query runs a dense-vector search and a BM25 sparse search, merged with reciprocal rank fusion (k=100).
file: `packages/core/src/context.ts`
>             console.log(`[Context] 🔍 Executing hybrid search with RRF reranking...`);
>             const searchResults: HybridSearchResult[] = await this.vectorDatabase.hybridSearch(
>                 collectionName,
>                 searchRequests,
>                 {
>                     rerank: {
>                         strategy: 'rrf',
>                         params: { k: 100 }
>                     },

### 5. technique: Long-running indexing is a non-blocking tool: the index call returns at once, a status tool reports coarse progress, and search works on partial results while warning the agent that results may be incomplete.
file: `packages/mcp/src/handlers.ts`
>                 indexingStatusMessage = `\n⚠️  **Indexing in Progress**: This codebase is currently being indexed in the background. Search results may be incomplete until indexing completes.`;
file: `docs/dive-deep/asynchronous-indexing-workflow.md`
> - **`index_codebase`** - Starts background indexing, returns immediately
> - **`search_code`** - Searches codebase (works during indexing with partial results)

### 6. technique: Tool errors tell the agent the next action: an unindexed codebase returns an error naming index_codebase, and a lost collection says to re-index with force=true; tool descriptions also tell the agent to ask the user before a destructive force re-index.
file: `packages/mcp/src/handlers.ts`
>                                 text: `Error: Codebase '${absolutePath}' is not indexed. Please index it first using the index_codebase tool.`
file: `packages/mcp/src/index.ts`
> - If indexing is attempted on an already indexed path, and a conflict is detected, you MUST prompt the user to confirm whether to proceed with a force index (i.e., re-indexing and overwriting the previous index).

### 7. technique: Index freshness via a Merkle DAG of file hashes: re-indexing only touches added, removed or modified files; embedding failures abort the whole pipeline instead of being skipped per file, to avoid a silently partial index.
file: `AGENTS.md`
> `FileSynchronizer` builds a Merkle DAG (`merkle.ts`) of file hashes to compute `{added, removed, modified}` between runs.
file: `packages/core/src/context.ts`
>  * an EmbeddingError is always re-thrown so that the entire indexing
>  * pipeline stops. This prevents silent partial indexing: Milvus would
>  * otherwise receive zero vectors while the snapshot marks files as done.

### 8. technique: Syntax-aware chunking: code is split on tree-sitter nodes for logical units (functions, classes, methods), falling back to a character splitter for unsupported languages or parse failures.
file: `packages/core/src/splitter/ast-splitter.ts`
>     typescript: ['function_declaration', 'arrow_function', 'class_declaration', 'method_definition', 'export_statement', 'interface_declaration', 'type_alias_declaration'],
file: `packages/core/src/splitter/ast-splitter.ts`
>                 console.warn(`[ASTSplitter] ⚠️  Failed to parse AST for ${language}, falling back to LangChain: ${filePath || 'unknown'}`);
