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
