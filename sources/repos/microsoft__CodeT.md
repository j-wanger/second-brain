---
repo: microsoft__CodeT
url: https://github.com/microsoft/CodeT
commit: 35f54d60b152cc31d134b788e702878ad613d9f7
studied: 2026-11-16
files_read: [README.md, CodeT/README.md, CodeT/src/agreement.py, RepoCoder/README.md, RepoCoder/run_pipeline.py, RepoCoder/build_prompt.py, RepoCoder/search_code.py, RepoCoder/make_window.py, DIVERSE/README.md, DIVERSE/code/src/verifier_metrics.py]
---
A Microsoft research monorepo of three 2022-2023 code/reasoning projects: CodeT (pick among sampled programs using model-generated tests), RepoCoder (repository-level code completion with iterative retrieve-generate), and DIVERSE (verifier-weighted voting over sampled reasoning chains).

## Items

### 1. finding: Selecting among sampled solutions with model-generated tests (CodeT) raised HumanEval pass@1 to 65.8%, an absolute 18.8% gain on code-davinci-002
file: `CodeT/README.md`
> For example, we improve the pass@1 on HumanEval to 65.8%, an increase of absolute 18.8% on the OpenAI *code-davinci-002* model, and an absolute 20+% improvement over previous state-of-the-art results.
limits: none stated in the repo beyond the model named; released samples use temperature 0.8, top-p 0.95, 100 samples (per generated_data file names).

### 2. technique: Dual execution agreement: run every sampled solution on every generated test, group solutions by the exact set of tests they pass, and rank each group by (number of tests passed) x sqrt(number of solutions in the group)
file: `CodeT/src/agreement.py`
> solution_set = self.caseset_passed_solutions_by_task[task_id][case_set]
>                 solution_set_score = math.sqrt(len(solution_set))
>                 case_set_score = len(case_set)
file: `CodeT/src/agreement.py`
> flatted_case_set_passed_solutions.append((solution_str_set, case_set_score*solution_set_score))
file: `CodeT/README.md`
> The more test cases a solution can pass, and the more test-driven siblings the solution has, the better the solution is. Hence, We execute the code solutions using the test cases and chooses the best solution based on such dual execution agreement.

### 3. finding: Iterative retrieval-generation (RepoCoder) improved zero-shot repository-level code completion by over 10% on the RepoEval benchmark and beat single-pass retrieval-augmented completion
file: `RepoCoder/README.md`
> We test the performance of RepoCoder and show that it significantly improves the zero-shot code completion baseline by over 10% and consistently outperforms the vanilla retrieval-augmented code completion approach.
limits: metric for the 10% not named in this sentence (scoring script computes Exact Match and Edit Similarity); function-level execution evaluation uses a private library that is not released.

### 4. technique: RepoCoder's second retrieval pass uses the model's first draft completion as the query: the draft is spliced into the file, windowed, and used to retrieve similar repo snippets for a second generation
file: `RepoCoder/make_window.py`
> for sample in [prediction['choices'][i]['text'] for i in range(len(prediction['choices']))]:
>                 # TODO actually only one sample is generated
>                 sample_lines = [i for i in sample.splitlines() if i.strip()]
>                 new_code_lines = code_lines[:line_no] + sample_lines
file: `RepoCoder/run_pipeline.py`
>     # build prompt for the RepoCoder method
>     prediction_path = 'predictions/rg-one-gram-ws-20-ss-2_samples.0.jsonl'
>     run_RepoCoder_method(CONSTANTS.api_benchmark, repos, window_sizes, slice_sizes, prediction_path)

### 5. technique: Retrieved repo context is packed under a token budget of half the model window (2000 tokens Codex, 1000 CodeGen) and at most 10 snippets, each prefixed with its source file path and commented out, most similar placed nearest the code
file: `RepoCoder/build_prompt.py`
>         if tokenizer == CodexTokenizer:
>             self.tokenizer = CodexTokenizer()
>             self.max_retrieval_length = 2000  # half of the max length of the model
>         elif tokenizer == CodeGenTokenizer:
>             self.tokenizer = CodeGenTokenizer()
>             self.max_retrieval_length = 1000
file: `RepoCoder/build_prompt.py`
>         self.max_examples = 10  # maximum number of examples to be included in the prompt
file: `RepoCoder/build_prompt.py`
>         f_path_comment = f'# the below code fragment can be found in:'

### 6. technique: Retrieval excludes windows from the same file that are not entirely before the completion point, preventing the ground truth from leaking into the retrieved context; similarity is Jaccard over tokens on 20-line windows with stride 2
file: `RepoCoder/search_code.py`
>             # now we know that the repo line is in the same file as the hole
>             if metadata['end_line_no'] <= query_line['metadata']['context_start_lineno']:
>                 context_is_not_after_hole.append(True)
>                 continue
file: `RepoCoder/run_pipeline.py`
>     window_sizes = [20]
>     slice_sizes = [2]  # 20 / 2 = 10

### 7. instance: DIVERSE combines voting over many sampled reasoning chains with a trained verifier that weights each candidate, and reports the ablations (no verifier, no voting) as separate metrics (unmeasured)
file: `DIVERSE/README.md`
> - `eval_weighted_voting_top1_accuracy@100`: solve rate of DIVERSE (our approach);
> - `eval_voting_top1_accuracy@100`: solve rate of DIVERSE w/o verifier (i.e., each candidate is weighted equally);
> - `eval_verifier_top1_accuracy@100`: solve rate of DIVERSE w/o voting (i.e., selecting the candidate with highest verifier score).
