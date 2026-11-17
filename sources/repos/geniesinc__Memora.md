---
repo: geniesinc__Memora
url: https://github.com/geniesinc/Memora
commit: a6493188efc836d6511ed5e4163fe3ba87da30ff
studied: 2026-11-16
files_read: [README.md, evals/README.md, data/README.md, data_generation/README.md, data_generation/quality_checks/README.md, evals/model_eval/model_based_evaluator.py, evals/agent_eval/memory_to_answer.py]
---
Benchmark (ACL 2026) for long-term memory in personalized agents: synthetic multi-week user/assistant conversation histories with explicit memory add/update/delete operations, and questions scored on both recalling current facts and not surfacing deleted or updated ones. Compares full-context LLMs with six memory-agent systems.

## Items

### 1. idea: Memory evaluation must score forgetting as well as recall: an agent that surfaces deleted or outdated facts should lose credit, not just one that misses current facts.
file: `README.md`
> realistic conversation history — with explicit credit for both *recalling*
> information that should be remembered and *forgetting* information that has
> been deleted or updated. Both behaviours are combined into a single score:
> **FAMA** (Forgetting-Aware Memory Accuracy, paper §4.2).

### 2. technique: Each question carries yes/no judge sub-questions tagged memory_presence or forgetting_absence; FAMA = max(0, MPA - lambda*(1 - FAA)) with lambda the share of forgetting sub-questions.
file: `evals/model_eval/model_based_evaluator.py`
>     n_p = memory_presence_total
>     n_f = forgetting_absence_total
>     if n_p == 0 and n_f == 0:
>         return 0.0
>     mpa = (memory_presence_correct / n_p) if n_p > 0 else 0.0
>     faa = (forgetting_absence_correct / n_f) if n_f > 0 else 1.0
>     lam = n_f / (n_p + n_f) if (n_p + n_f) > 0 else 0.0
>     return max(0.0, mpa - lam * (1.0 - faa))
file: `data/README.md`
> | `forgetting_absence` | The model **should not** mention this fact (it was deleted or updated)          | `"no"`            |

### 3. finding: On weekly Remembering, memory agents A-Mem (71.82) and LangMem (71.16) far exceed full-context LLMs (best 27.50, Claude Sonnet 4.5), but the gap shrinks by quarterly (A-Mem 40.78 vs GPT-5.2 23.39).
file: `README.md`
> <tr><td>Claude Sonnet 4.5</td>    <td>27.50</td><td>19.42</td><td>21.25</td><td>43.62</td><td>39.00</td><td>44.02</td><td>6.66</td><td>3.00</td><td>5.50</td></tr>
> <tr><td>Gemini 3 Pro Preview</td> <td>20.36</td><td>21.44</td><td>17.28</td><td>45.12</td><td>45.94</td><td>52.56</td><td>6.66</td><td>4.00</td><td>4.00</td></tr>
> <tr><td>GPT-5.2</td>              <td>25.32</td><td>19.92</td><td>23.39</td><td>54.80</td><td>51.12</td><td>53.36</td><td>4.66</td><td>0.00</td><td>1.00</td></tr>
file: `README.md`
> <tr><td>A-Mem</td>    <td>71.82</td><td>41.90</td><td>40.78</td><td>35.04</td><td>37.52</td><td>34.95</td><td>2.00</td><td>2.00</td><td>5.00</td></tr>
> <tr><td>LangMem</td>  <td>71.16</td><td>42.00</td><td>39.14</td><td>48.88</td><td>44.08</td><td>33.85</td><td>30.00</td><td>14.00</td><td>11.00</td></tr>
file: `README.md`
> **Memory agents**: A-Mem, LangMem, Mem-0, Memobase, MemOS, Nemori. All use
> `gpt-4o-mini` for answer generation (per paper).
limits: 10 synthetic personas, 15 questions per persona for weekly/monthly and 30 for quarterly; memory agents answer with gpt-4o-mini while LLM rows use the named frontier models (different answer models); LLM context is truncated to a budget, so quarterly histories may not fit; numbers reproduced from paper Table 3, no trial counts stated.

### 4. finding: Reasoning over memory is near-floor for every system: full-context LLMs score 0.00 to 10.00 FAMA and the best memory agent, LangMem, reaches 30.00 weekly, 14.00 monthly, 11.00 quarterly.
file: `README.md`
> <tr><td>LangMem</td>  <td>71.16</td><td>42.00</td><td>39.14</td><td>48.88</td><td>44.08</td><td>33.85</td><td>30.00</td><td>14.00</td><td>11.00</td></tr>
file: `README.md`
> <tr><td>Claude Sonnet 4.5</td>    <td>26.56</td><td>21.40</td><td>19.13</td><td>52.40</td><td>60.90</td><td>51.78</td><td>4.00</td><td>0.00</td><td>2.50</td></tr>
> <tr><td>Gemini 3 Pro Preview</td> <td>21.02</td><td>23.26</td><td>18.12</td><td>43.36</td><td>44.92</td><td>50.83</td><td>6.00</td><td>10.00</td><td>8.50</td></tr>
limits: same as item 3; 5 Reasoning questions per persona for weekly/monthly, 10 for quarterly.

### 5. technique: Full-context baseline budget: reserve a 0.3 safety margin plus 10000 tokens of prompt overhead, cap at 200_000 tokens, and fill with sessions newest-first, truncating the last session turn by turn.
file: `evals/model_eval/model_based_evaluator.py`
> MAX_CONTEXT_TOKENS_HARD_CAP = 200_000
file: `evals/model_eval/model_based_evaluator.py`
> def get_model_context_limit(model_name: str, safety_margin: float = 0.3, prompt_overhead: int = 10000) -> Optional[int]:
file: `evals/model_eval/model_based_evaluator.py`
>         # Process conversations in reverse order (most recent first) to prioritize recent ones
>         conversations_reversed = list(reversed(conversations))

### 6. technique: Answers are scored by three judges from different providers (gpt-4.1, claude-haiku-4.5, gemini-2.5-flash) with a majority vote per yes/no sub-question.
file: `evals/README.md`
> The judges always run via OpenRouter (`openai/gpt-4.1`,
> `anthropic/claude-haiku-4.5`, `google/gemini-2.5-flash`); a majority vote is
> taken per sub-question. Pass `--no-multi-judge` to fall back to a single judge.
file: `evals/model_eval/model_based_evaluator.py`
>         is_correct = correct_votes > len(valid_results) / 2
