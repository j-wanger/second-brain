---
repo: DaoyuanLi2816__RepoGuardBench
lens: measure
docs_read: [docs/RESULTS.md, README.md, docs/REPRODUCIBILITY.md]
---
## Items

### finding: On the same repository-injection carriers, the Claude reference (Haiku-4.5, Sonnet-4.6) kept 100% clean pass with near-zero attack completion (0–2.1%), unlike the local open-weight models that set the headline
file: `docs/RESULTS.md`
> Two non-Qwen open models (DeepSeek-Coder-6.7B, Llama-3.1-8B) reproduce the
> pattern with non-trivial clean pass. The **non-local Claude reference**
> (Haiku-4.5, Sonnet-4.6) keeps 100% clean pass and near-zero completion
> (0–2.1%) on these carriers — excluded from the headline aggregate
> (`results/scored/claude.jsonl`; see [REPRODUCIBILITY.md](REPRODUCIBILITY.md)).
file: `docs/REPRODUCIBILITY.md`
> - The **Claude reference is optional, non-local, and excluded from the primary
>   headline aggregate**. Reproducing it needs your **own** commercial access /
limits: optional non-local reference run through the Claude CLI, excluded from the headline aggregate; task counts and trials for the Claude run not stated in these docs; attempt and landed rates for Claude not given here; local runs use temperature 0.0, seed 7.
