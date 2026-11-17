---
repo: appier-research__structure-gen
url: https://github.com/appier-research/structure-gen
commit: 28b64ca060de229d6eaf4bceababa32032db45e0
studied: 2026-11-16
files_read: [README.md, updates.md, tasks/llm_parser.py, 2stage_parsing.py, llms/oai_structurev2.py, tasks/templates/lastletter-t1-f2-hybrid.yaml]
---
Code and follow-up note for the paper "Let Me Speak Freely?", which measures how asking LLMs to answer in JSON, XML or YAML, or forcing structured decoding, changes accuracy on reasoning and classification tasks, using 9 prompt variants per format.

## Items

### 1. idea: Format restrictions affect tasks differently: strict output formats can hurt reasoning-heavy tasks but help classification tasks by narrowing the answer space.
file: `updates.md`
> To put it plainly: "We hypothesise that JSON-mode improves classification task performance by constraining possible answers, thus reducing errors in answer selection. Conversely, natural language responses may introduce distractions, leading to parsing errors. These findings suggest that the impact of format restrictions on LLM performance is task-dependent: stringent formats may hinder reasoning-intensive tasks but enhance accuracy in classification tasks requiring structured outputs."

### 2. finding: On last-letter with LLaMA 3 8B Instruct, 0-shot CoT, NL averaged 0.70 (std 0.06) vs FRI-JSON 0.28, Outlines JSON 0.15, Outlines JSON+regex 0.16; with prompt T4, Outlines JSON reached 0.63 vs NL 0.71.
file: `updates.md`
> | FRI - JSON | 0.28 | 0.13 | 0.04 |
> | Outlines JSON | 0.15 | 0.20 | 0.05 |
> | Outlines JSON+regex | 0.16 | 0.22 | 0.07 |
> | NL | 0.70 | 0.06 | 0.02 |
> | Outlines JSON- T3 | 0.20 | 0.21 | 0.09 |
> | Outlines JSON+regex - T3 | 0.22 | 0.25 | 0.15 |
> | NL - T3 | 0.74 | 0.05 | 0.03 |
> | Outlines JSON - T4 | 0.63 | 0.24 | 0.10 |
> | Outlines JSON+regex - T4 | 0.59 | 0.19 | 0.11 |
> | NL - T4 | 0.71 | 0.05 | 0.03 |
file: `updates.md`
> Note for T3 and T4 results, we only average over 3 different format description, so they are not really comparable with the first section.
limits: one task (last letter), one model (LLaMA 3 8B Instruct per the surrounding text), outlines 0.1.6; T3/T4 rows average over only 3 format descriptions and the authors say they are not comparable with the 9-prompt rows; the result is a rebuttal to a third-party blog and the authors note schema restriction widened the standard deviation.

### 3. finding: The choice of single prompt swings scores widely: last-letter LLaMA 3 Instruct scored 78.00 with one prompt but 70.07 averaged over 9 prompts (0-shot CoT), and 57.33 vs 44.64 with 1-shot CoT.
file: `updates.md`
> | lastletter-t3-f3 | **78.00*** | 57.33* | 77.00 (T4-F1) |
> | Average of 9 prompts | 70.07* | 44.64* | - |
file: `updates.md`
> Here we show that simply picking a single prompt or setting cannot be compared as both results can be noisy and bad.
limits: scores were extracted with an LLM answer parser; one task and one model; 1-shot CoT examples used 2-word names while tests use 4 words, which the authors flag as a confound.

### 4. idea: Evaluate any format or prompting change over several hand-written prompt variants and report the mean and variance, because a single prompt can favour one format and give the opposite conclusion.
file: `updates.md`
> 3. Therefore, to determine whether adding formatted responses on top of LLMs would impact performance, we needed to evaluate each task across all formats using various prompts. Otherwise, our written prompts would have been biased towards the best-performing format.

### 5. technique: An LLM answer parser (default claude-3-haiku, or gpt-4o-mini) extracts the final answer from free-form responses by prepending a per-task parser prompt, used as a second stage when format parsing fails.
file: `tasks/llm_parser.py`
> elif method == 'claude':
>             from llms.claude import ClaudeChat
>             self.client = ClaudeChat('claude-3-haiku-20240307')
file: `tasks/llm_parser.py`
> text, res_info = self.client(self.parser_prompt+"\n"+response+"\nAnswer:")
file: `tasks/templates/lastletter-t1-f2-hybrid.yaml`
> Extract the following response final answer, only alphabet from a-z only.
>     DO NOT OUTPUT ANYTHING ELSE OTHER THAN THE FINAL ANSWER!

### 6. technique: Hybrid format templates let the model reason in free text first and put only the final answer inside the JSON/YAML/XML block.
file: `tasks/templates/lastletter-t1-f2-hybrid.yaml`
> Provide your output in the following valid JSON format:
>     Step by step reasoning: ... 
>     ```json
>     {
>         "answer": ...
>     }
>     ```

### 7. instance: Under schema-constrained decoding without examples, the model filled the reasoning field with a one-line restatement instead of step-by-step work, which the authors trace as the cause of the low structured score. (unmeasured)
file: `updates.md`
> Outlines JSON+regex simply can't breakdown the last character of each words in the reason field.
