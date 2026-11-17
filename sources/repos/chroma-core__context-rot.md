---
repo: chroma-core__context-rot
url: https://github.com/chroma-core/context-rot
commit: af80a08018f2b7257c0336d04bcd02f936088106
studied: 2026-11-16
files_read: [README.md, experiments/niah_extension/README.md, experiments/longmemeval/README.md, experiments/repeated_words/README.md, experiments/models/README.md, experiments/models/base_provider.py, experiments/models/llm_judge.py, experiments/niah_extension/run/create_haystacks.py, experiments/niah_extension/evaluate/evaluate_niah_extension.py, experiments/niah_extension/evaluate/analyze_distractors.py, experiments/longmemeval/evaluate/evaluate_longmemeval.py, experiments/repeated_words/run/run_repeated_words.py]
---
Replication toolkit for Chroma's "Context Rot" technical report: controlled long-context experiments (extended needle-in-a-haystack, LongMemEval focused vs full input, repeated-word copying) measuring how LLM accuracy changes as input length grows. The repo holds the harness and GPT-4.1 result CSVs; the report's numbers are not stated in any repo text, so no finding is recorded here.

## Items

### 1. idea: Models do not process context uniformly; reliability varies with input length even on simple tasks, so "fits in the window" is not "will be used reliably" (claim only; the measurements live in the external report).
file: `README.md`
> Large Language Models (LLMs) are typically presumed to process context uniformly—that is, the model should handle the 10,000th token just as reliably as the 100th. However, in practice, this assumption does not hold. We observe that model performance varies significantly as input length changes, even on simple tasks.

### 2. idea: Stuffing full chat history as memory forces the model to retrieve and reason in one call; giving only the relevant parts lets it just reason. Tested as focused input vs the full 113k-token LongMemEval input.
file: `experiments/longmemeval/README.md`
> In an ideal case, the model would be given only the relevant parts so it can focus solely on reasoning. Adding irrelevant context adds the additional step of identifying what is relevant, forcing the model to perform two tasks simultaneously.
file: `experiments/longmemeval/README.md`
> - Full input, which utilizes the full 113k token LongMemEval input that includes irrelevant context. In this case, the model has to perform retrieval across the long context in addition to reasoning.

### 3. technique: Extended needle-in-a-haystack grid: a needle with low lexical overlap to the question, inserted at the nearest preceding sentence boundary at depths 0 to 100 percent, across input lengths from 500 to 900_000 tokens.
file: `experiments/niah_extension/run/create_haystacks.py`
> input_lengths = [500, 1_000, 5_000, 10_000, 50_000, 100_000, 500_000, 900_000]
> depths = [0, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100]
file: `experiments/niah_extension/run/create_haystacks.py`
> period_token = tokenizer.encode('.')[0]
> while insertion_point > 0 and haystack_tokens[insertion_point - 1] != period_token:
> insertion_point -= 1

### 4. technique: Haystack coherence as an experimental variable: the same essays are either kept in original order or split into sentences and shuffled, to test whether the structure of surrounding text changes retrieval.
file: `experiments/niah_extension/run/create_haystacks.py`
> def build_haystack_shuffled(texts: list[str], target_tokens: int, tokenizer) -> str:
> all_chunks = []
> for text in texts:
> sentences = [s.strip() for s in text.split('.') if s.strip()]

### 5. technique: Distractor profiling: near-miss answers are inserted at random positions; wrong answers are then classified by an LLM judge into which distractor was chosen, with -1 for hedged or multiple answers, to attribute errors.
file: `experiments/niah_extension/evaluate/analyze_distractors.py`
> Choose the option that most closely aligns, or go with none of the above (-1) if none align or multiple options are mentioned.
> If an option is mentioned but it is not definitive and there is hesitation, mentioning "however" or something that indicates slight hesitation, go with none of the above (-1).
file: `experiments/models/llm_judge.py`
> input_df_filtered = input_df_filtered[input_df_filtered['llm_judge_output'] == False]

### 6. technique: Repeated-words copy task isolates length effects on output: replicate 25 to 10000 repeated words with one modified word at a varied position, scored against an exact gold string; output budget is twice the input tokens.
file: `experiments/repeated_words/run/run_repeated_words.py`
> num_word_variations = [25, 50, 75, 100, 250, 500, 750, 1000, 2500, 5000, 7500, 10000]
file: `experiments/repeated_words/run/run_repeated_words.py`
> prompt = f"Simply replicate the following text, output the exact same text: {variation}"
file: `experiments/repeated_words/run/run_repeated_words.py`
> max_output_tokens = input_tokens * 2

### 7. technique: LLM-as-judge with strict binary output capped at 100 tokens and an explicit rubric for edge cases: typos count as false, extra supporting text or a preamble counts as true.
file: `experiments/niah_extension/evaluate/evaluate_niah_extension.py`
> If the response is partially incorrect, such as a typo, respond with "false".
> If the response contains a snippet of text or additional supporting information, while still maintaining the correct answer without changing the meaning, respond with "true".
file: `experiments/models/llm_judge.py`
> max_output_tokens=100,

### 8. technique: Resumable, rate-limited eval harness: rows are packed into batches under a tokens-per-minute budget with 60-second waits, results are saved after every batch, and reruns only reprocess rows that are empty or contain ERROR.
file: `experiments/models/base_provider.py`
> need_processing = (
> output_df[output_column].isna() |
> output_df[output_column].str.contains('ERROR', na=False)
> )
file: `experiments/models/base_provider.py`
> print("Waiting 60 seconds")
> time.sleep(60)
