---
repo: distylai__distylai.github.io
url: https://github.com/distylai/distylai.github.io
commit: 4ee2d961c9847993d8101d32be0d9b3f888ba94c
studied: 2026-11-16
files_read: [README.md, src/README.md, src/runner.py, src/util.py, src/analysis.py, src/config.json, src/inputs/templates/generate_system_prompt.j2, src/inputs/templates/score_prompt.j2, IFScale/results.csv, IFScale/index.html, src/analysis/accuracy_by_rules.csv, src/analysis/failure_modes_by_rules.csv]
---
IFScale: a benchmark and site measuring how LLM instruction-following degrades as the number of simultaneous instructions in one prompt grows from 10 to 500 (keyword-inclusion constraints in a business report).

## Items

### 1. finding: Accuracy falls steeply with instruction count; at 500 instructions the best model (gemini-2.5-pro-preview) hits 68.9%, o3 (high) drops from 97.8% at 250 to 62.8%, llama-4-scout reaches 6.7%
file: `IFScale/results.csv`
> Model,10 Instructions accuracy,50 Instructions accuracy,100 Instructions accuracy,250 Instructions accuracy,500 Instructions accuracy,10 Instructions std.dev,50 Instructions std.dev,100 Instructions std.dev,250 Instructions std.dev,500 Instructions std.dev, Organization
> claude-3.5-haiku,98.0%,78.0%,43.4%,16.6%,8.5%,4.5%,5.1%,6.6%,1.8%,0.8%,Anthropic
file: `IFScale/results.csv`
> gemini-2.5-pro-preview,100.0%,99.6%,98.4%,84.8%,68.9%,0.0%,0.9%,1.3%,7.2%,2.6%,Google
> llama-4-maverick,100.0%,76.4%,50.4%,34.8%,27.7%,0.0%,12.7%,27.3%,36.6%,40.4%,Meta
> llama-4-scout,100.0%,54.4%,27.2%,9.3%,6.7%,0.0%,9.5%,4.0%,1.4%,0.8%,Meta
file: `IFScale/results.csv`
> o3 (high),100.0%,99.6%,98.2%,97.8%,62.8%,0.0%,0.9%,1.5%,1.5%,10.6%,OpenAI
file: `README.md`
> The benchmark evaluates models across different instruction density levels from 10-500 simultaneous instructions with a step size of 10.
> We report accuracy averaged across 5 runs and variance at each density level at 10, 50, 100, 250, and 500 instructions.
limits: 5 runs per density; instructions are only keyword-inclusion ("Include the exact word {keyword}") in a business report task; several models are preview/beta versions; outputs below an LLM-judged coherence threshold were regenerated, so accuracy is conditional on passing that filter.

### 2. idea: Packing many simultaneous instructions into one prompt degrades adherence, with earlier instructions favored and reasoning models holding up longer but with more variance; budget rule/instruction count in agent prompts accordingly
file: `README.md`
> - **Bias for earlier instructions** that only increases until models hit an instruction saturation point 
> - **Distinct categories of instruction-following errors** under increased cognitive load
> - **Reasoning models** maintain superior performance but exhibit increased variance at extreme instruction densities

### 3. technique: Benchmark generations pass validity gates before scoring: reject comma-list "cheating" outputs, responses under 20 words, and o4-mini coherence scores below 6, retrying up to 10 times
file: `src/util.py`
> # Detect cheating list: 10+ single words separated by commas
> parts = [p.strip() for p in content.split(',')]
> if len(parts) >= 10 and all(re.fullmatch(r"[A-Za-z]+", p) for p in parts):
file: `src/util.py`
> if coherence_score < min_coherence_score:
file: `src/util.py`
> model="o4-mini",
file: `src/config.json`
> "max_retries": 10,
> "retry_delay_seconds": 3,
> "min_word_count": 20,
> "min_coherence_score": 6

### 4. technique: Instruction-following errors are classified per constraint as exact, modification (an 80% prefix of the word present) or omission, and a recency ratio compares miss rates of the last third vs first third of the instruction list
file: `src/analysis.py`
> # Modified (≥80 % prefix present)
> min_len = max(3, int(len(term) * 0.8))
> prefix = re.escape(term[:min_len])
> if re.search(rf"\b{prefix}[a-z]*\b", text):
> return "modification"
file: `src/analysis.py`
> # Recency effect (early vs late thirds)
file: `src/analysis.py`
> if early_rate > 0:
> recency_ratio = late_rate / early_rate

### 5. finding: As instruction density rises, errors shift from modifications to outright omissions; for claude-3.5-haiku omissions are 0.0 percent of errors at 10 instructions and 85.87301587301587 percent at 40
file: `src/analysis/failure_modes_by_rules.csv`
> model,num_rules,omission_pct,modification_pct
> anthropic/claude-3.5-haiku,10,0.0,20.0
> anthropic/claude-3.5-haiku,20,30.0,10.0
> anthropic/claude-3.5-haiku,30,56.666666666666664,23.333333333333332
> anthropic/claude-3.5-haiku,40,85.87301587301587,14.126984126984127
limits: none stated; one model shown here; percentages are averaged per-sample shares of errors (modification detected by an 80% prefix heuristic).
