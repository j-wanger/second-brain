---
repo: suzgunmirac__dynamic-cheatsheet
url: https://github.com/suzgunmirac/dynamic-cheatsheet
commit: 5cfe3c37e8e52b1d858d0f3df46e7f17c50991b9
studied: 2026-11-16
files_read: [README.md, prompts/generator_prompt.txt, prompts/curator_prompt_for_dc_cumulative.txt, prompts/curator_prompt_for_dc_retrieval_synthesis.txt, dynamic_cheatsheet/language_model.py, dynamic_cheatsheet/utils/extractor.py, dynamic_cheatsheet/utils/execute_code.py, run_benchmark.py]
---
Code for the Dynamic Cheatsheet paper: test-time learning for black-box LMs via a self-curated, evolving memory (a "cheatsheet") of reusable strategies and code that is passed into the prompt of each next query, with cumulative, retrieval and hybrid variants and stored benchmark outputs.

## Items

### 1. idea: An LM can improve at inference time without weight updates or labels by curating a concise memory of transferable strategies and code across queries, instead of keeping full transcripts
file: `README.md`
> Dynamic Cheatsheet (DC) endows black-box language models with the ability to store and reuse insights across queries. Rather than repeatedly re-discovering solutions or making the same mistakes, DC enables models to accumulate and leverage strategies, code snippets, and problem-solving techniques without modifying the underlying model parameters.
file: `README.md`
> * **Self-Curated Storage**: Automatically focuses on concise, transferable snippets rather than entire transcripts

### 2. finding: With DC, GPT-4o on Game of 24 rose from about 10% to 99%; Claude 3.5 Sonnet more than doubled on AIME; equation balancing near-perfect vs about 50% baseline; +9% GPQA-Diamond, +8% MMLU-Pro Engineering and Physics
file: `README.md`
> * **Mathematics**: Claude 3.5 Sonnet's accuracy more than doubled on AIME math exams by retaining algebraic insights
> * **Puzzles**: GPT-4o's success rate on Game of 24 increased from approximately 10% to 99% after discovering and reusing Python-based solutions
> * **Arithmetic**: Near-perfect accuracy on tasks like balancing equations (compared to baseline ~50%)
> * **Knowledge-Intensive Tasks**: 9% improvement on GPQA-Diamond and 8% boost on MMLU-Pro Engineering and Physics problems
limits: none stated in the repo (details deferred to the paper); README does not say which DC variant produced each number; benchmark script defaults to temperature 0.0 and shuffles the dataset with seed=10, so query order is one fixed permutation.

### 3. technique: Cumulative DC runs a generator call with the current cheatsheet, then a curator call that sees the question, the full model answer and the old cheatsheet and rewrites the whole cheatsheet; if no cheatsheet tag is returned the old one is kept
file: `dynamic_cheatsheet/language_model.py`
> cheatsheet_prompt = cheatsheet_template.replace("[[QUESTION]]", input_txt).replace("[[MODEL_ANSWER]]", generator_output).replace("[[PREVIOUS_CHEATSHEET]]", current_cheatsheet)
file: `dynamic_cheatsheet/language_model.py`
> # Extract the new cheatsheet from the output (if present); otherwise, return the old cheatsheet
>                 new_cheatsheet = extract_cheatsheet(response=cheatsheet_output, old_cheatsheet=current_cheatsheet)
file: `prompts/curator_prompt_for_dc_cumulative.txt`
> N.B. Keep in mind that once the cheatsheet is updated, any previous content not directly included will be lost and cannot be retrieved. Therefore, make sure to explicitly copy any (or all) relevant information from the previous cheatsheet to the new cheatsheet!!!

### 4. instance: Curator prompt asks the model to judge the answer's correctness before storing it, tag entries with source questions, keep a per-entry usage count for prioritization, and cap the cheatsheet at about 2000-2500 words; none of this is enforced in code (unmeasured)
file: `prompts/curator_prompt_for_dc_cumulative.txt`
> Before updating the cheatsheet, however, you should first assess the correctness of the provided solution and strategically incorporate code blocks, insights, and solutions into the new cheatsheet.
file: `prompts/curator_prompt_for_dc_cumulative.txt`
> 4. Implement a Usage Counter
>    - Each entry must include a usage count: Increase the count every time a strategy is successfully used in problem-solving.
>    - Use the count to prioritize frequently used solutions over rarely applied ones.
file: `prompts/curator_prompt_for_dc_cumulative.txt`
> N.B. Make sure that all information related to the cheatsheet is wrapped inside the <cheatsheet> block. The cheatsheet can be as long as circa 2000-2500 words.

### 5. technique: Retrieval-synthesis variant embeds past inputs, takes the top-k (default 3) by cosine similarity, places them most-similar-last next to the question, and has the curator synthesize them into a per-query cheatsheet
file: `dynamic_cheatsheet/language_model.py`
> similarities = cosine_similarity([current_original_input_embedding], prev_original_input_embeddings)
>                 top_k_indices = np.argsort(similarities[0])[::-1][:retrieve_top_k]
file: `dynamic_cheatsheet/language_model.py`
> # Add the previous input-output pairs to the cheatsheet (reverse order so most similar is last/closest to the question)
file: `dynamic_cheatsheet/language_model.py`
> retrieve_top_k: int = 3,

### 6. technique: Model-triggered code execution: when output ends a code block followed by "EXECUTE CODE!", the code runs (subprocess, 3 s timeout) and the result is fed back, up to a max depth, with a last-round warning to finalize
file: `dynamic_cheatsheet/language_model.py`
> if allow_code_execution and code_execution_flag in output:
file: `dynamic_cheatsheet/language_model.py`
> warning_txt = " (This is the last round. No more code execution will be allowed. Please present your final solution now.)"
file: `dynamic_cheatsheet/utils/execute_code.py`
> def execute_code_with_timeout(code: str, timeout: int = 3) -> str:
