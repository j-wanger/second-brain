---
repo: zedong-peng__memorytax
url: https://github.com/zedong-peng/memorytax
commit: 2f79ab3c704c54a9b1fda7142e0b6c156d7afe5f
studied: 2026-11-16
files_read: [README.md, papers/README.md, src/README.md, papers/arxiv/main.tex, papers/arxiv/tables/results.tex, papers/arxiv/tables/cross.tex, src/methods/agent/README.md, src/methods/agent/prompt.txt, src/common/llm.py, src/common/usage.py]
---
Code, data and paper for a small empirical study comparing designed agent memory (Mem0, Zep), plain retrieval (BM25), full context and coding agents searching the raw conversation file (Pi, Codex, Claude Code) on one LoCoMo conversation with three models, recording accuracy and full cost per cell. Its run harness also logs every API request durably for exact replay on resume.

## Items

### 1. finding: Designed memory helps only the weak model: Mem0 scores 78% vs 74% full context with GPT-4o-mini, but not with GPT-6 Luna (80% vs 92%) or Opus 5.5 (95% vs 95%); Mem0's build alone costs more than a full-context rollout.
file: `papers/arxiv/main.tex`
> With GPT-4o-mini, Mem0 scores highest. It scores 78\%, against 74\% for both full context and BM25; Zep scores 43\%.
file: `papers/arxiv/main.tex`
> With the two stronger models, the patch stops helping. With GPT-6 Luna, full context scores 92\%, BM25 82\%, Mem0 80\% and Zep 51\%; Zep's graph holds 128 facts from the 19 sessions, against 195 with Claude Opus 5.5. With Claude Opus 5.5, Mem0 and full context both score 95\% and Zep 87\%
file: `papers/arxiv/main.tex`
> The patch is not free. Mem0's build alone costs more than full context's whole rollout with the same model: \$0.56 against \$0.43 with GPT-4o-mini, \$0.45 against \$0.29 with GPT-6 Luna and \$25.88 against \$17.84 with Claude Opus 5.5 (Figure~\ref{fig:cumulative}). Its questions are cheaper, so the build would pay for itself after 372, 545 and 596 questions on the same history; LoCoMo asks 152.
limits: one LoCoMo conversation (conv-26, 419 turns, 152 questions), one run per cell; GPT-4o-mini judge with a lenient rubric and at least one wrong answer key; history fits every context window; Mem0 and Zep at default settings; list prices.

### 2. finding: Memory quality is capped by the model that writes it: on Zep's GPT-4o-mini graph, readers GPT-4o-mini, GPT-6 Luna and Opus 5.5 score 43%, 43%, 45%; on Opus 5.5's graph, 66%, 71%, 87%.
file: `papers/arxiv/main.tex`
> A stronger reader does not recover what the writer left out. On Zep's GPT-4o-mini graph, GPT-4o-mini, GPT-6 Luna and Claude Opus 5.5 score 43\%, 43\% and 45\%; on the graph Claude Opus 5.5 wrote, 66\%, 71\% and 87\%. Mem0 keeps the order with smaller gaps: 78\%, 83\% and 84\% from GPT-4o-mini's store, 89\%, 91\% and 95\% from Claude Opus 5.5's.
limits: one conversation, one run per cell, GPT-4o-mini judge; differences of a few questions may not hold in a second run.

### 3. finding: A coding agent searching the raw history file with its own tools (Pi, Opus 5.5) scored 99% for $6.95 per rollout vs full context 95% for $17.84, reading about 10,000 input tokens per question against 28,900.
file: `papers/arxiv/main.tex`
> Pi with Claude Opus 5.5 is the top of the frontier in Figure~\ref{fig:frontier}.
file: `papers/arxiv/main.tex`
> No other cell scores higher: Pi scores 99\% for \$6.95 a rollout, while full context with the same model scores 95\% for \$17.84. Pi reads about 10,000 input tokens a question, 7,900 of them cached, against 28,900 for full context. Codex and Claude Code score 98\% and 97\% for \$25.41 and \$28.41
file: `papers/arxiv/main.tex`
> On the 88 questions without photo evidence, Pi scores 100\%, and full context, Mem0, Codex and Claude Code 99\% each (Table~\ref{tab:photos}). With the same input, then, Pi matches full context for less than half its cost. Whether searching the record answers more than reading all of it, this study does not settle.
limits: most of the accuracy lead comes from photo captions only the agents could read; on the 88 photo-free questions the methods differ by one answer; one conversation, one run per cell; Pi's one miss is a wrong answer key.

### 4. finding: With a weak model, coding agents mostly fail to use their search tools: with GPT-4o-mini Codex scores 28% and Claude Code 29% because they seldom open the conversation file and answer from the question alone; Pi scores 63%.
file: `papers/arxiv/main.tex`
> The agents score 63\% (Pi), 28\% (Codex) and 29\% (Claude Code): Codex opens the conversation file for three questions in four and Claude Code almost never, and otherwise they answer from the question alone.
limits: one conversation, one run per cell; GPT-4o-mini judge.

### 5. idea: Designed memory fixes what to keep before any question arrives; a strong model may need less designed memory and better model-driven search tools (exact, semantic, vector) over the raw record, with designed memory surviving as a cost trade-off when many questions share one history.
file: `papers/arxiv/main.tex`
> More broadly, a strong model may need less designed memory and better tools: exact, semantic and vector search over the raw record, driven by the model itself~\citep{pi2026,codex2026}.
file: `papers/arxiv/main.tex`
> Designed memory may survive as a cost trade-off when many questions share one history (Figure~\ref{fig:cumulative}).

### 6. technique: Every model request is saved before it is sent and keyed by call sequence; on resume a verified saved response is replayed without calling or paying again, and a resumed request that differs from the recorded one raises an error.
file: `src/common/llm.py`
>             response_path = directory / "response.json"
>             previous = verified(response_path, identity)
>             if previous is not None:
>                 self.local.last = {
>                     **previous["timing"],
>                     "replayed": True,
>                     "call_id": str(directory),
>                     "base_url": conn["base_url"],
>                 }
>                 return previous["body"]
>             intent = directory / "request.json"
>             if intent.exists() and read(intent) != identity:
>                 raise ValueError("Resumed API request differs from recorded request")
>             save(intent, identity)
file: `src/README.md`
> - `manifest.json`: data, code, models, settings and prices. A resume is refused if any of them differs; a new configuration needs a new directory.

### 7. technique: Cost ledger counts failed or uncertain requests and reports an unknown cost as null rather than zero, so a total is never silently understated.
file: `src/common/usage.py`
> def nullable_total(entries, field):
>     values = [entry.get(field) for entry in entries]
>     return sum(values) if all(value is not None for value in values) else None
file: `src/common/usage.py`
>             "provider_reported_cost_usd": None if failed else billed_cost(entries),
>             "estimated_list_cost_usd": None if failed else standard_cost(entries),
file: `src/README.md`
> Failed or uncertain requests are in the ledger too; an unknown cost is null, never zero.

### 8. instance: Each agent question runs in a fresh container and fresh session holding only the data file, with egress restricted to the model endpoint and web search off, so the agent cannot look the answer up (unmeasured).
file: `src/methods/agent/README.md`
> - **Isolation**: while the agent runs, Harbor's egress control lets through only the model endpoint, or the proxy. Codex and Claude Code have web search off; Pi has none.
