---
repo: Litmeb__RAW-RAG
url: https://github.com/Litmeb/RAW-RAG
commit: 95639191e9547219b426710e50fe1a36235e26fc
studied: 2026-11-16
files_read: [README.md, scripts/paper/README.md, scripts/paper/conditions.json, methods/EverCore/evaluation/README.md, methods/EverCore/evaluation/docs/meme_agentic_memory_step_audit.md, methods/EverCore/evaluation/src/adapters/rag_adapter.py, methods/EverCore/evaluation/src/adapters/mem0_adapter.py, methods/EverCore/evaluation/config/systems/rag.yaml, methods/EverCore/evaluation/config/systems/mem0_local_no_update_delete.yaml, methods/EverCore/evaluation/config/prompts.yaml, methods/EverCore/evaluation/tools/analyze_meme_step_trace.py]
---
Paper code for "Is Complex Agentic Memory Always Needed? Naive RAG Is Stronger Than We Thought": a raw-history dense-retrieval-plus-rerank baseline (RAW-RAG) evaluated against agentic memory systems (Mem0, MemOS, EverMemOS, MemMachine, Memora, etc.) on long-term conversation memory benchmarks, with a shared add/search/answer/evaluate harness.

## Items

### 1. finding: Naive RAG over raw history ranks first in 6 of 7 benchmark-model settings, beating the best agentic memory system by 0.13-5.53 points; it loses on MEME with DeepSeek-V4-Flash (43.19 vs 44.71).
file: `README.md`
> > necessary? We study RAW-RAG, a naive RAG baseline using dense retrieval and
> > reranking over raw history to supply evidence to a reader LLM. Across LoCoMo,
> > LongMemEval, MEME, and MemoryAgentBench, RAW-RAG ranks first among the compared
> > memory systems in six of seven benchmark-model settings, outperforming the
> > strongest compared agentic memory system by 0.13-5.53 points. We investigate
file: `README.md`
> | MEME | DeepSeek-V4-Flash | 43.19 | **MemMachine (44.71)** | -1.52 |
file: `README.md`
> LoCoMo uses 1,540 non-adversarial questions from 10 conversations; LongMemEval
> uses 500 examples. MEME reports the six-task macro-average over 1,188
> phase-specific questions from 100 episodes. MemoryAgentBench reports the mean
> of four capability macro-averages over 2,071 questions from 14 sources.
limits: readers GPT-4o-mini, GPT-4.1-mini, DeepSeek-V4-Flash; LLM judges (GPT-4o-mini-2024-07-18 x3 or GPT-4o-2024-11-20) per scripts/paper/README.md; "Best compared memory system" excludes Full-context; authors scope conclusions to "the evaluated conversation tasks"; manuscript results, single runs per condition.

### 2. finding: Adding memory processing on top of raw retrieval hurts: on MemoryAgentBench (GPT-4o-mini) atomic-fact extraction scores 28.70, summary augmentation 42.51, graph expansion 42.54 vs 48.32 raw; dropping reranking gives 44.40; returning one item costs 11.73 points.
file: `README.md`
> - **Retrieval quality matters.** Removing reranking reduces MemoryAgentBench
>   Total from 48.32 to 44.40 with GPT-4o-mini. Returning only one item reduces it
>   by 11.73 points; simply increasing retrieval depth is not always better.
> - **More memory processing is not automatically better.** In the same
>   MemoryAgentBench ablation, atomic-fact extraction, summary augmentation,
>   and graph expansion score 28.70, 42.51, and 42.54, respectively, versus
>   48.32 for RAW-RAG.
limits: single benchmark (MemoryAgentBench, 2,071 questions from 14 sources) and single reader (GPT-4o-mini); no seeds or trial counts stated.

### 3. finding: Disabling Mem0's UPDATE/DELETE memory mutations improves accuracy; transformed memory stores, even fully exposed to the reader, leave an accuracy gap versus raw evidence.
file: `README.md`
> 1. **Revisit explicit memory mutation.** Capable readers can resolve dynamic
>    states from sufficient raw evidence. Disabling UPDATE/DELETE improves
>    accuracy in the tested Mem0 configuration.
file: `README.md`
> > paths needed to derive them. Even complete access to transformed memory stores
> > leaves an accuracy gap relative to raw evidence, highlighting the importance
> > of preserving raw information. These findings challenge the necessity of
limits: no numbers given in the repo; "in the tested Mem0 configuration" only (mem0ai==1.0.11 local SDK per config).

### 4. technique: Enforce a memory mutation policy in code, not in the prompt: wrap the memory LLM's generate call and rewrite its JSON so UPDATE becomes ADD and DELETE becomes NONE before the memory library acts on it.
file: `methods/EverCore/evaluation/src/adapters/mem0_adapter.py`
>         Mem0 v1 makes its mutations from the JSON returned by the second LLM
>         call in ``Memory._add_to_vector_store``.  Rewriting that response is
>         deliberately done before Mem0 consumes it, rather than merely asking
>         the LLM to comply in a prompt: this guarantees the benchmark cannot
>         invoke ``_update_memory`` or ``_delete_memory`` even on a malformed or
>         non-compliant model response.  An update's replacement text remains as
>         a new fact; a delete is a no-op.
file: `methods/EverCore/evaluation/src/adapters/mem0_adapter.py`
>             if event == "UPDATE":
>                 rewritten["event"] = "ADD"

### 5. technique: Raw-history memory: 256-token windows with 32-token overlap, embed, take 128 cosine candidates, cross-encoder rerank to 15, optionally reorder selected windows chronologically before the reader; no LLM extraction at ingest.
file: `scripts/paper/README.md`
> Retrieval uses 256-token windows with 32-token overlap, 128 candidates, and
> 15 selected windows. MemoryAgentBench keeps fact-consolidation units atomic
> and uses the selected windows without turn expansion. MEME presents evidence
> chronologically.
file: `methods/EverCore/evaluation/config/systems/rag.yaml`
>   chunk_size: 256
>   chunk_overlap: 32
file: `methods/EverCore/evaluation/src/adapters/rag_adapter.py`
>         reranked, selection_metadata = self._select_final_rerank_results(all_reranked)
>         ranked_candidates = list(enumerate(reranked, 1))
>         if self.sort_selected_chunks_by_time:
>             ranked_candidates.sort(key=self._selected_chunk_time_sort_key)

### 6. technique: Temporal visibility filter before retrieval: any chunk containing a turn dated after the question date is dropped, so memory cannot leak future information into the answer.
file: `methods/EverCore/evaluation/src/adapters/rag_adapter.py`
>         question_date = question_dt.date()
>         first_turn, last_turn = turn_range
>         for turn_idx in range(first_turn, last_turn + 1):
>             if turn_idx >= len(turn_filter_dates):
>                 continue
>             turn_date = turn_filter_dates[turn_idx]
>             if turn_date is not None and turn_date > question_date:
>                 return False
>         return True

### 7. technique: Incremental ingestion re-embeds only the mutable tail: full-size chunks are frozen, and each new message regenerates only the last partial chunk plus new ones, so per-message cost is bounded by the overlap tail.
file: `methods/EverCore/evaluation/src/adapters/rag_adapter.py`
>         Sequential latency experiments instead keep a token stream in memory:
>         chunks that already reached ``chunk_size`` remain immutable, while the
>         last partial chunk and any newly opened chunks are regenerated and
>         embedded.  This makes work at step N depend on the new content and the
>         bounded overlap tail, not on re-embedding the entire prefix.

### 8. finding: RAW-RAG timing on a 10-episode, 110-question MEME run: 50.32 s add-to-ready, 255.59 s search, 305.91 s total.
file: `README.md`
> **Efficiency.** On the paper's 10-episode, 110-question MEME timing experiment,
> RAW-RAG takes 50.32 seconds for add-to-ready and 255.59 seconds for search,
> totaling 305.91 seconds. Answer generation and evaluation are excluded.
limits: 10 episodes, 110 questions; answer generation and evaluation excluded; comparison numbers for other systems are only in the figure.

### 9. technique: Per-step error-propagation audit for memory pipelines: each write/read step is judged pass/fail/not_observable/replayable/not_applicable/judge_error per question, and adjacent steps are classed preserved/new_error/propagated/recovered; unobservable steps leave the denominator.
file: `methods/EverCore/evaluation/docs/meme_agentic_memory_step_audit.md`
> For adjacent observable steps, the transition is `preserved` (pass→pass), `new_error` (pass→fail), `propagated` (fail→fail), or `recovered` (fail→pass). The main cumulative measures are the number of failed steps per question, the fraction of questions that have failed at least once by each step, and final accuracy conditioned on the number of failed steps.
file: `methods/EverCore/evaluation/tools/analyze_meme_step_trace.py`
>             kind = {("pass", "pass"): "preserved", ("pass", "fail"): "new_error", ("fail", "fail"): "propagated", ("fail", "pass"): "recovered"}[pair]
file: `methods/EverCore/evaluation/docs/meme_agentic_memory_step_audit.md`
> 2. Do not put `not_observable`, `replayable`, `not_applicable`, or `judge_error` in the denominator of a step error rate.

### 10. finding: An independent reproduction (GoodMem) of the LoCoMo RAW-RAG result got 88.68 vs 89.07 (GPT-4o-mini) and 93.48 vs 93.70 (GPT-4.1-mini).
file: `README.md`
> | GPT-4o-mini | 89.07 | 88.68 |
> | GPT-4.1-mini | 93.70 | 93.48 |
limits: LoCoMo only; reproduction used the embedding model, reranker and retrieval depths from Table 10 of the paper.
