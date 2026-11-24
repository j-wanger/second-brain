---
repo: eyuansu62__agent-retrieval-bench
url: https://github.com/eyuansu62/agent-retrieval-bench
commit: 9e4d68937f29d5967afd62f4f6a24c1478298133
studied: 2026-11-16
files_read: [README.md, paper/main.tex, docs/v1_4_paper_claims.md, docs/v1_4_trajectory_results.md, docs/agent_retrieval_bench_v1_blog.md, src/agent_retrieval_bench/openai_context_agent.py, src/agent_retrieval_bench/context_cost.py, src/agent_retrieval_bench/bcy_curve.py, src/agent_retrieval_bench/dataset_validity.py]
---
Agent Retrieval Bench is a benchmark for the context-acquisition step of coding agents: given a workflow signal (PR intent, review comment, failure trace, anchored edit) and a repo frozen at the base commit, find the files the agent must read next, or abstain. It reports static retrievers, logged agent trajectories and a seed-intervention pilot.

## Items

### 1. idea: Define retrieval relevance by what the agent needs to read next, not by query-file similarity: a trace's visible test frame or the file a review comment sits on is not the answer.
file: `README.md`
> ARB differs from generic semantic code search in its relevance definition.
> Relevant files are selected by the next need of the coding workflow, not by
> query-file text similarity alone. A failure trace may expose a test while the
> needed file is its root-cause implementation; a review comment may name one
> file while the missing constraint lives elsewhere.

### 2. finding: At about 3 final files, an iterative search/read agent (GPT-5.4-mini strict-context) reaches overall file F1 0.3113 versus 0.1198 for RepoMap@4 and 0.0721 for lexical@3 taken as final context.
file: `docs/v1_4_paper_claims.md`
> | lexical@3 final context | 3.00 | 0.0721 | 0.0255 | 0.0746 | 0.1191 |
> | RepoMap@3 final context | 3.00 | 0.1102 | 0.1082 | 0.0633 | 0.1495 |
> | RepoMap@4 final context | 4.00 | 0.1198 | 0.1165 | 0.0756 | 0.1583 |
> | GPT-5.4-mini strict-context | 3.16 | 0.3113 | 0.2516 | 0.1732 | 0.4835 |
file: `docs/v1_4_paper_claims.md`
> Limit: this does not prove that GPT-5.4-mini is the best agent or that static retrieval is obsolete. RepoMap@20 still has strong recall as a candidate generator, especially on `trace2code`.
limits: 287 samples, one model run (GPT-5.4-mini), file-level only; static rows score 0 on line F1 because ranked details store file lists, not read windows; authors say it does not show static retrieval is obsolete.

### 3. finding: Finding the right file is not reading the right span: on trace2code the agent's final-file recall is 0.8960 but line F1 is 0.0312, with 36 samples selecting a gold file and zero line overlap.
file: `docs/v1_4_paper_claims.md`
> - `trace2code.final_file_recall=0.8960`
file: `docs/v1_4_paper_claims.md`
> - `trace2code.line_f1@trajectory=0.0312`
> - 36 `trace2code` samples have at least one gold file selected but zero line-level overlap.
file: `docs/v1_4_paper_claims.md`
> Limit: current agent logs record whole-file reads for many actions, so line metrics are conservative and depend on logged windows.
limits: one GPT-5.4-mini run over 101 trace2code samples; line metrics conservative because many logged reads are whole-file.

### 4. technique: Strict final context: the agent's `final` action is refused until it has read at least 3 files, and any final file it never read is rejected and diverted to `suggested_unread_files`, so the answer context is always a subset of what entered context.
file: `src/agent_retrieval_bench/openai_context_agent.py`
>     max_actions: int = 9,
>     min_reads: int = 3,
file: `src/agent_retrieval_bench/openai_context_agent.py`
>             unread_final_files = [path for path in requested_final_files if path not in read_set]
>             if unread_final_files:
>                 last_error = (
>                     "final context_files may include only files that were successfully read. "
file: `src/agent_retrieval_bench/openai_context_agent.py`
> - Final context_files must be a non-empty subset of Files already read.
> - If you want to mention useful files that were not read, put them only in suggested_unread_files, not context_files.

### 5. finding: Without the strict rule, 146/287 agent answers cited files they had never read; the strict run brought this to 0 and slightly raised file F1 (0.3007 to 0.3113) with fewer read steps (979 to 918).
file: `docs/v1_4_trajectory_results.md`
> | openai_gpt54mini_v1 | exploratory | 287 | 979 | n/a | 0.3007 | 0.0136 | 0.0000 | 0 | 146 |
> | openai_gpt54mini_v2_strict_context | canonical | 287 | 918 | 907 | 0.3113 | 0.0143 | 0.0000 | 0 | 0 |
file: `docs/v1_4_paper_claims.md`
> Limit: raw model suggestions can still mention unread files. In the strict run these are isolated as `suggested_unread_files` and excluded from `final_files`.
limits: one model (GPT-5.4-mini), one run per variant, 287 samples; prompts differ between v1 and v2 beyond the strict rule.

### 6. technique: Budgeted Context Yield: rank files, render each as `### {path}` plus content, pack greedily by rank under a token budget (4k/8k/16k/32k), prefix-truncate only at the boundary, count headers against the budget, and score the share of gold files exposed.
file: `src/agent_retrieval_bench/bcy_curve.py`
>         header_tokens = count_tokens(f"### {path}\n")
>         content_tokens = count_tokens(text)
>         separator_tokens = 1 if text else 0
>         total_tokens = header_tokens + content_tokens + separator_tokens
file: `src/agent_retrieval_bench/bcy_curve.py`
>             included_after_header = max(0, remaining - header_tokens)
>             included_content_tokens = min(content_tokens, included_after_header)
file: `README.md`
> - **Context budgets:** canonical Budgeted Context Yield (BCY) uses token-based
>   ranked-file packing and is reported over 4k/8k/16k/32k budgets.

### 7. finding: The best retriever depends on the context budget: on 58 edit2ripple samples pplx-embed leads at 4k, Qwen3-Embedding-8B at 8k, pplx and Qwen3-4B tie at 16k, and Qwen3-4B leads at 32k.
file: `paper/main.tex`
> The budget winner changes as context grows: Qwen3-Embedding-8B leads at 8k, pplx and Qwen3-Embedding-4B tie at 16k, and Qwen3-Embedding-4B leads at 32k.
file: `paper/main.tex`
> Table~\ref{tab:edit2ripple} reports 58 audited samples and recomputes every budget point with the canonical file-level BCY protocol. Qwen3-Embedding-4B has the best broad file coverage (Recall@20 0.7112), while pplx-embed-v1-4b has the best MRR and the best yield at 4k.
limits: 58 samples; larger-budget points computed from stored top-20 files and are lower bounds when those do not fill the budget; README notes the pplx run is provisional because of a tokenizer warning.

### 8. finding: Post-hoc reciprocal-rank fusion (k=60) of Qwen3-Embedding-8B and RepoMap top-20 lists raises overall MRR from 0.2296 to 0.2713 and Recall@20 from 0.7070 to 0.7331; semantic and structural retrievers are complementary.
file: `paper/main.tex`
> we apply reciprocal-rank fusion (RRF, \(k=60\)) to the stored top-20 file rankings from Qwen3-Embedding-8B and RepoMap.
file: `paper/main.tex`
> This simple fusion improves overall MRR from the best single-run value of 0.2296 to 0.2713 and improves overall Recall@20 from 0.7070 to 0.7331. On \code{trace2code}, it also raises Recall@20 above both inputs (0.8795 versus 0.8366 for RepoMap and 0.7970 for Qwen3-Embedding-8B). The result does not make a single universal retriever: \code{code2test} MRR remains slightly below Qwen3-Embedding-4B.
limits: 287-sample positive core; fusion uses only stored top-20 rankings; README notes published RepoMap scores predate a determinism fix and reruns may differ.

### 9. finding: Interactive agents never touch any gold file on 35.2% (GPT-5.4-mini strict) and 27.2-29.3% (Codex CLI) of samples, yet static and agent hits are complementary: for Codex GPT-5.4 vs RRF at top 20, 0.164 of samples are retriever-only and 0.077 agent-only.
file: `paper/main.tex`
> Even with interactive exploration, the logged agents never touch any gold file on 35.2\% of OpenAI strict-context samples and 27.2--29.3\% of Codex samples.
file: `paper/main.tex`
> \caption{Trajectory-conditioned complementarity for Codex CLI GPT-5.4 at top 20. Rows sum to one over the 287 positive-core samples.}
file: `paper/main.tex`
> RRF(Qwen3-8B+RepoMap) & 0.652 & 0.164 & 0.077 & 0.108 & 1.373 \\
file: `paper/main.tex`
> Retriever-only cases are samples where static retrieval finds gold that the agent never touches; agent-only cases are the reverse, where interaction reaches gold that the static retriever misses.
limits: 287 positive-core samples, one logged run per agent; measures context acquisition, not patch success.

### 10. finding: Seeding a fixed closed-tool Codex GPT-5.5 agent with retrieved files lifts final file F1 from 0.3222 (no seed) to 0.3967 (RRF) versus 0.3437 for a random non-gold seed, with fewer post-seed tokens (1856.7 vs 3681.7); an oracle seed reaches 0.6337.
file: `paper/main.tex`
> The agent policy and tool budget are fixed: Docker-isolated Codex GPT-5.5 can only request evaluator-mediated \code{list\_dir}, \code{grep}, \code{read\_file}, and \code{submit} actions.
file: `paper/main.tex`
> No seed & 45 & 0.3222 & 0.0000 & 0.5111 & 3.0 & 3.71 & 2137.3 & 0.0 \\
> Random & 45 & 0.3437 & 0.0215 & 0.7333 & 3.0 & 8.49 & 3681.7 & 2427.8 \\
file: `paper/main.tex`
> RRF & 45 & 0.3967 & 0.0744 & 0.8000 & 1.0 & 5.42 & 1856.7 & 3298.8 \\
> Oracle & 45 & 0.6337 & 0.3115 & 1.0000 & 0.0 & 4.18 & 1736.4 & 1781.3 \\
file: `paper/main.tex`
> The paired deltas in Table~\ref{tab:seed-intervention-paired} are deliberately more conservative than aggregate averages: seeded runs can worsen some samples. The result is therefore not that retrieval always improves an agent.
limits: 45-sample pilot (15 per task family), one agent (Codex GPT-5.5) under a fixed closed-tool policy; random context alone already helps; seeded runs worsen some samples (RRF: 33.3% worsened vs 42.2% improved); not a causal claim about patch success.

### 11. finding: Top-score thresholding is not a reliable abstention signal: a lexical threshold frozen on the balanced split raises natural-split selective success@20 only from 0.461 to 0.496, and BM25's threshold lowers it from 0.429 to 0.290 by passing only 0.214 of positives.
file: `paper/main.tex`
> The frozen lexical threshold transfers best: on the natural split it reaches 0.706 balanced accuracy and raises selective success@20 from 0.461 to 0.496.
file: `paper/main.tex`
> Its threshold rejects 0.976 of no-gold samples but passes only 0.214 of positives, reducing natural-split selective success@20 from 0.429 to 0.290.
file: `README.md`
> Selective retrieval exposes a negative result. Under repo-grouped
> cross-validation on the 50 natural no-gold cases, top-score thresholding with
> Lexical, BM25, or Jina does not improve selective success over always returning
> a ranking.
limits: 82 no-gold samples reused across splits, so the paper calls it a prevalence-transfer diagnostic, not independent held-out calibration; README's repo-grouped CV over the 50 natural no-gold cases finds no improvement at all, a stricter result than the paper table.

### 12. technique: Automated leakage screen on every query: an exact gold path, raw patch markers, review-leakage markers or the fix commit hash in the query are fatal flags; gold basename, stem or symbol mentions are recorded as non-fatal.
file: `src/agent_retrieval_bench/dataset_validity.py`
>         flags.append(flag("exact_gold_path", exact_hits, fatal=True))
file: `src/agent_retrieval_bench/dataset_validity.py`
>         flags.append(flag("gold_basename", basename_hits, fatal=False))
file: `src/agent_retrieval_bench/dataset_validity.py`
>         flags.append(flag("raw_patch_marker", ["diff/patch marker"], fatal=True))
>     if contains_review_leakage(normalized_query):
>         flags.append(flag("review_leakage", ["review leakage marker"], fatal=True))
>     commit_hits = fix_commit_hits(sample, normalized_query)
>     if commit_hits:
>         flags.append(flag("fix_commit_hash", commit_hits, fatal=True))

### 13. finding: Best retriever flips by workflow signal: Qwen3-Embedding-4B leads overall MRR (0.2296) but scores 0.0827 MRR on trace2code, where vectorless RepoMap leads with 0.2742 and lexical is second at 0.2075.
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

### 14. finding: Recall@20 does not predict budgeted context yield: RepoMap has higher overall R@20 than Qwen3-Embedding-4B (0.6367 vs 0.6143) but gold coverage within an 8k budget of 0.0592 vs 0.2516.
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | Qwen3-Embedding-4B | `all_files` | 287 | 0.2852 | 0.4102 | 0.6143 | 0.2296 | 0.2516 | `Qwen3-Embedding-4B_summary.json` |
file: `docs/v1_3_reviewed_model_leaderboard.md`
> | aider-style-repomap | `all_files` | 287 | 0.3033 | 0.4728 | 0.6367 | 0.2120 | 0.0592 | `repomap_all_files_summary.json` |
file: `docs/paper_draft_v1_1.md`
> The main metrics are Recall@5, Recall@10, Recall@20, MRR, and `gold_coverage@8k`. Recall@k measures the fraction of gold files retrieved in the top k unique files. MRR uses the first ranked gold file. `gold_coverage@8k` estimates whether gold appears within an 8k-character ranked context budget.
limits: 287 samples, one run per model; Gold@8k here is the older 8k-character estimate, not the later token-based BCY; the source does not explain the gap.

### 15. finding: Early precision vs depth: Qwen3-Embedding-4B has the highest overall MRR but Qwen3-Embedding-8B finds at least one gold file in the top 20 more often (Any@20 0.7944 vs 0.6864).
file: `docs/paper_draft_v1_1.md`
> Qwen3-Embedding-4B has the highest overall MRR, but Qwen3-Embedding-8B has broader top-20 coverage (`0.7944` vs. `0.6864`). This suggests that the 4B model places its successful hits earlier, while the 8B model retrieves at least one gold file for more samples by depth 20.
limits: V1.1 paper draft ("not yet camera-ready"), 287 samples, one run per model.

### 16. finding: Baselines are complementary: only 22 of 287 samples are missed at top 20 by every one of seven static retrievers (3 of 101 on trace2code).
file: `docs/paper_draft_v1_1.md`
> | overall | 287 | 265 | 22 |
file: `docs/paper_draft_v1_1.md`
> | `trace2code` | 101 | 98 | 3 |
file: `docs/paper_draft_v1_1.md`
> Only 22 of 287 samples are missed by every reported baseline at top 20. This supports the interpretation that ARB exposes complementary retrieval behavior, not just uniformly impossible examples.
limits: V1.1 paper draft; union over seven baselines is an oracle choice, not a deployable method.

### 17. finding: Restricting candidates to test files lifts RepoMap code2test MRR from 0.1962 to 0.3875 but drops trace2code MRR from 0.2745 to 0.0000; the authors treat file-type filters as oracle information, not a fix.
file: `docs/paper_draft_v1_1.md`
> | aider-style-repomap | `all_files` | 0.2125 | 0.1962 | 0.1558 | 0.2745 |
> | aider-style-repomap | `code_only` | 0.2283 | 0.2284 | 0.1590 | 0.2829 |
> | aider-style-repomap | `tests_only` | 0.1984 | 0.3875 | 0.1984 | 0.0000 |
file: `docs/paper_draft_v1_1.md`
> Restricting candidates to `tests_only` sharply improves `code2test`, but it collapses `trace2code` to zero because source-file golds are removed. Conversely, `code_only` improves vectorless overall MRR, especially by reducing distracting non-source candidates. These results are useful diagnostically, but they should not replace the official `all_files` leaderboard. Task-specific filters can act like oracle information about the target file type.
limits: V1.1 draft; vectorless baselines only (lexical, RepoMap); RepoMap numbers predate the later determinism fix (V1.3 leaderboard has slightly different values).

### 18. finding: Community LLM-reranked retriever Oko 0.9.1 vs 0.5.0: MRR rose on the dev half (0.4072 to 0.4418) but stayed flat on held-out (0.3687 to 0.3703), after held-out was seen as a regression check during development.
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

### 19. finding: Oko (ripgrep/BM25 shortlist plus a paid per-chunk LLM reranker) reaches Recall@20 0.7019 and MRR 0.4043 on 345 samples vs RepoMap 0.636 / 0.216, at about $0.62 per run.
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

### 20. finding: Adding compiler-resolved code-graph neighbours to BM25 (CodeNib graph expansion) lowered Recall@20 by 0.047 vs plain BM25 on the 290 samples with a graph; MRR and BCY@8k showed no gain.
file: `docs/community_results.md`
> 290 samples with a graph, graph expansion lowered Recall@20 by 0.047 against
> BM25 (95% bootstrap interval −0.085 to −0.007). MRR fell by 0.002 (−0.005 to
> +0.002), and BCY@8k showed no net change (−0.016 to +0.014). CodeNib's Go graph omits `_test.go` files, which hurts code2test.
limits: community submission, one run; graph built for 190 of 218 snapshots; Go graph omits test files, which the authors say hurts code2test; graph indexing cost 22,541 s.

### 21. finding: Fusing BM25 and dense rankings (RRF k=60) raised Recall@20 over dense alone (0.5972 vs 0.5736) but lowered MRR (0.2144 vs 0.2425) and BCY@8k (0.3101 vs 0.3355).
file: `docs/community_results.md`
> | Method | Source | Recall@5 | Recall@20 | MRR | BCY@8k |
> | --- | --- | ---: | ---: | ---: | ---: |
> | CodeNib dense | released corpus | 0.2940 | 0.5736 | 0.2425 | 0.3355 |
> | CodeNib hybrid | released corpus | 0.2804 | 0.5972 | 0.2144 | 0.3101 |
file: `docs/community_results.md`
> | Hybrid | Both of the above | File-level reciprocal rank fusion (k = 60) of the BM25 and dense file rankings |
limits: community submission (CodeNib), one run per method over 345 samples; dense model is Qwen3-Embedding-0.6B with 512-token query truncation (124 of 345 queries exceed it); equal-weight fusion only.

### 22. finding: A tokenizer detail matters: splitting camelCase identifiers in CodeNib's BM25 raised dev-half Recall@20 from 0.4233 to 0.4654, closing the gap to ARB's own BM25.
file: `docs/community_results.md`
> BM25 tokenizer does not split camelCase identifiers, and splitting them closes
> the gap to ARB's BM25 on dev (Recall@20 0.4233 → 0.4654). The BM25 row above
limits: diagnosis on the 164-sample dev half only; not included in the reported (released) BM25 row; one run.
