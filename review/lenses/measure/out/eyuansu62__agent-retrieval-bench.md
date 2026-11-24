---
repo: eyuansu62__agent-retrieval-bench
lens: measure
docs_read: [docs/agent_retrieval_bench_v1_blog_zh.md, docs/community_results.md, docs/paper_dataset.md, docs/paper_draft_v1_1.md, docs/paper_outline.md, docs/v1_1_completion_audit.md, docs/v1_3_reviewed_model_leaderboard.md, docs/v1_analysis.md, README.md]
---
## Items

### finding: Best retriever flips by workflow signal: Qwen3-Embedding-4B leads overall MRR (0.2296) but scores 0.0827 MRR on trace2code, where vectorless RepoMap leads with 0.2742 and lexical is second at 0.2075.
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | Qwen3-Embedding-4B | `all_files` | 287 | 0.2852 | 0.4102 | 0.6143 | 0.2296 | 0.2516 | `Qwen3-Embedding-4B_summary.json` |
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | aider-style-repomap | `all_files` | 101 | 0.4488 | 0.7195 | 0.8366 | 0.2742 | 0.0693 | `repomap_all_files_summary.json` |
> | lexical | `all_files` | 101 | 0.3432 | 0.4818 | 0.6964 | 0.2075 | 0.1287 | `lexical_all_files_summary.json` |
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | Qwen3-Embedding-4B | `all_files` | 101 | 0.0743 | 0.1815 | 0.5050 | 0.0827 | 0.0495 | `Qwen3-Embedding-4B_summary.json` |
file: `docs/v1_3_reviewed_model_leaderboard.md`
> 4. `trace2code` remains structure-heavy: RepoMap is first and lexical is second by MRR, ahead of all embedding models.
limits: 287 samples (101 trace2code), single-shot file ranking over all_files, one run per model; V1.3 reviewed leaderboard supersedes the V1 (225-sample) tables in docs/v1_analysis.md and the zh blog; detail artifacts not stored in the repo.

### finding: Recall@20 does not predict budgeted context yield: RepoMap has higher overall R@20 than Qwen3-Embedding-4B (0.6367 vs 0.6143) but gold coverage within an 8k budget of 0.0592 vs 0.2516.
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | Qwen3-Embedding-4B | `all_files` | 287 | 0.2852 | 0.4102 | 0.6143 | 0.2296 | 0.2516 | `Qwen3-Embedding-4B_summary.json` |
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | aider-style-repomap | `all_files` | 287 | 0.3033 | 0.4728 | 0.6367 | 0.2120 | 0.0592 | `repomap_all_files_summary.json` |
file: `docs/paper_draft_v1_1.md`
> The main metrics are Recall@5, Recall@10, Recall@20, MRR, and `gold_coverage@8k`. Recall@k measures the fraction of gold files retrieved in the top k unique files. MRR uses the first ranked gold file. `gold_coverage@8k` estimates whether gold appears within an 8k-character ranked context budget.
limits: 287 samples, one run per model; Gold@8k here is the older 8k-character estimate, not the later token-based BCY; the source does not explain the gap.

### finding: Early precision vs depth: Qwen3-Embedding-4B has the highest overall MRR but Qwen3-Embedding-8B finds at least one gold file in the top 20 more often (Any@20 0.7944 vs 0.6864).
file: `docs/paper_draft_v1_1.md`
> Qwen3-Embedding-4B has the highest overall MRR, but Qwen3-Embedding-8B has broader top-20 coverage (`0.7944` vs. `0.6864`). This suggests that the 4B model places its successful hits earlier, while the 8B model retrieves at least one gold file for more samples by depth 20.
limits: V1.1 paper draft ("not yet camera-ready"), 287 samples, one run per model.

### finding: Baselines are complementary: only 22 of 287 samples are missed at top 20 by every one of seven static retrievers (3 of 101 on trace2code).
file: `docs/paper_draft_v1_1.md`
> | overall | 287 | 265 | 22 |
file: `docs/paper_draft_v1_1.md`
> | `trace2code` | 101 | 98 | 3 |
file: `docs/paper_draft_v1_1.md`
> Only 22 of 287 samples are missed by every reported baseline at top 20. This supports the interpretation that ARB exposes complementary retrieval behavior, not just uniformly impossible examples.
limits: V1.1 paper draft; union over seven baselines is an oracle choice, not a deployable method.

### finding: Restricting candidates to test files lifts RepoMap code2test MRR from 0.1962 to 0.3875 but drops trace2code MRR from 0.2745 to 0.0000; the authors treat file-type filters as oracle information, not a fix.
file: `docs/paper_draft_v1_1.md`
> | aider-style-repomap | `all_files` | 0.2125 | 0.1962 | 0.1558 | 0.2745 |
> | aider-style-repomap | `code_only` | 0.2283 | 0.2284 | 0.1590 | 0.2829 |
> | aider-style-repomap | `tests_only` | 0.1984 | 0.3875 | 0.1984 | 0.0000 |
file: `docs/paper_draft_v1_1.md`
> Restricting candidates to `tests_only` sharply improves `code2test`, but it collapses `trace2code` to zero because source-file golds are removed. Conversely, `code_only` improves vectorless overall MRR, especially by reducing distracting non-source candidates. These results are useful diagnostically, but they should not replace the official `all_files` leaderboard. Task-specific filters can act like oracle information about the target file type.
limits: V1.1 draft; vectorless baselines only (lexical, RepoMap); RepoMap numbers predate the later determinism fix (V1.3 leaderboard has slightly different values).

### finding: Community LLM-reranked retriever Oko 0.9.1 vs 0.5.0: MRR rose on the dev half (0.4072 to 0.4418) but stayed flat on held-out (0.3687 to 0.3703), after held-out was seen as a regression check during development.
file: `docs/community_results.md`
> | Oko 0.9.1 | dev | 164 | 0.5200 | 0.7168 | 0.4418 |
> | Oko 0.9.1 | heldout | 181 | 0.4656 | 0.6885 | 0.3703 |
> | Oko 0.5.0 | dev | 164 | 0.4391 | 0.6404 | 0.4072 |
> | Oko 0.5.0 | heldout | 181 | 0.4506 | 0.6461 | 0.3687 |
file: `docs/community_results.md`
> Oko 0.5.0 was tuned on the dev half only. Between 0.5.0 and 0.9.1, full
> 345-sample runs were one of several regression checks on some Oko changes, so
> for 0.9.1 the held-out half was seen during development, though nothing was
> tuned on it. MRR gained on dev and stayed flat on held-out.
limits: community submission, not on the main leaderboard; mean of three runs per version; hash-based dev/held-out split of 345 positive samples; reranker (Jev) version also changed between versions.

### finding: Oko (ripgrep/BM25 shortlist plus a paid per-chunk LLM reranker) reaches Recall@20 0.7019 and MRR 0.4043 on 345 samples vs RepoMap 0.636 / 0.216, at about $0.62 per run.
file: `docs/community_results.md`
> ### Results, all 345 positive samples
file: `docs/community_results.md`
> | Oko 0.9.1, jev-1.14.0 | 0.4915 | 0.7019 | 0.4043 | 0.5326 |
file: `docs/community_results.md`
> The issue compared Oko with RepoMap, Lexical, and BM25 rerun locally at
> `07014c9`: 0.636 / 0.216 / 0.384, 0.494 / 0.157 / 0.265, and 0.445 / 0.152 /
> 0.205 (Recall@20 / MRR / BCY@8k). That RepoMap run predates the determinism fix
> in #3 and is not comparable with a RepoMap rerun after it.
file: `docs/community_results.md`
> million input tokens, with free output, one run costs about $0.62. In the three
limits: community submission (tool maintainer), mean of three runs; 60 of 345 queries truncated at 4,000 bytes; the RepoMap comparison run predates a determinism fix and the doc says it is not comparable with later RepoMap reruns; selective-retrieval subsets not run.

### finding: Adding compiler-resolved code-graph neighbours to BM25 (CodeNib graph expansion) lowered Recall@20 by 0.047 vs plain BM25 on the 290 samples with a graph; MRR and BCY@8k showed no gain.
file: `docs/community_results.md`
> 290 samples with a graph, graph expansion lowered Recall@20 by 0.047 against
> BM25 (95% bootstrap interval −0.085 to −0.007). MRR fell by 0.002 (−0.005 to
> +0.002), and BCY@8k showed no net change (−0.016 to +0.014). CodeNib's Go graph omits `_test.go` files, which hurts code2test.
limits: community submission, one run; graph built for 190 of 218 snapshots; Go graph omits test files, which the authors say hurts code2test; graph indexing cost 22,541 s.

### finding: Fusing BM25 and dense rankings (RRF k=60) raised Recall@20 over dense alone (0.5972 vs 0.5736) but lowered MRR (0.2144 vs 0.2425) and BCY@8k (0.3101 vs 0.3355).
file: `docs/community_results.md`
> | Method | Source | Recall@5 | Recall@20 | MRR | BCY@8k |
> | --- | --- | ---: | ---: | ---: | ---: |
> | CodeNib dense | released corpus | 0.2940 | 0.5736 | 0.2425 | 0.3355 |
> | CodeNib hybrid | released corpus | 0.2804 | 0.5972 | 0.2144 | 0.3101 |
file: `docs/community_results.md`
> | Hybrid | Both of the above | File-level reciprocal rank fusion (k = 60) of the BM25 and dense file rankings |
limits: community submission (CodeNib), one run per method over 345 samples; dense model is Qwen3-Embedding-0.6B with 512-token query truncation (124 of 345 queries exceed it); equal-weight fusion only.

### finding: A tokenizer detail matters: splitting camelCase identifiers in CodeNib's BM25 raised dev-half Recall@20 from 0.4233 to 0.4654, closing the gap to ARB's own BM25.
file: `docs/community_results.md`
> BM25 tokenizer does not split camelCase identifiers, and splitting them closes
> the gap to ARB's BM25 on dev (Recall@20 0.4233 → 0.4654). The BM25 row above
limits: diagnosis on the 164-sample dev half only; not included in the reported (released) BM25 row; one run.
