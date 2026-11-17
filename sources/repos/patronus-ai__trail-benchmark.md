---
repo: patronus-ai__trail-benchmark
url: https://github.com/patronus-ai/trail-benchmark
commit: 0ffbed9db859b4a66250dc783fa4dccf86869595
studied: 2026-11-16
files_read: [README.md, benchmarking/run_eval.py, benchmarking/calculate_scores.py, benchmarking/processed_annotations_gaia/ (one sample)]
---
TRAIL is a benchmark of human-annotated agent execution traces (GAIA and SWE-bench splits) for testing whether LLMs can find and classify errors in agent traces; the repo holds the data, the judge prompt and the scoring script.

## Items

### 1. finding: On 148 annotated agent traces containing 841 errors, the best LLM reaches only 11% accuracy at localizing and categorizing errors
file: `README.md`
> TRAIL(Trace Reasoning and Agentic Issue Localization) is a benchmark dataset of 148 annotated AI agent execution traces containing 841 errors across reasoning, execution, and planning categories. Created from real-world software engineering and information retrieval tasks, it challenges even state-of-the-art LLMs, with the best model achieving only 11% accuracy, highlighting the difficulty of trace debugging for complex agent workflows.
limits: none stated in the repo (models, metric behind "accuracy" and per-model numbers are in the paper/image, not in the text)

### 2. technique: LLM-as-judge trace debugging with a fixed three-branch error taxonomy (reasoning, system execution, planning/coordination); the judge must emit leaf category, span-id location, evidence and impact as JSON
file: `benchmarking/run_eval.py`
> - You must be exhaustive and find all the errors in the trace. Only include the final subcategories of the taxonomy (i.e. "Resource Not Found" and not "API Issues" or "System Execution Errors").
file: `benchmarking/run_eval.py`
> "location": "[INSERT LOCATION OF ERROR HERE]", # The location of the error in the trace (span id)
file: `benchmarking/run_eval.py`
> - In the case of "Resource Abuse" error, only mark the last instance of the error in the trace as the location of the error. For all other errors, you must mark the first instance of the error in the trace as the location of the error.

### 3. instance: The taxonomy names context-specific agent failures as first-class categories: context handling failures (overflow, forgetting) and resource abuse (excess tool calls from memory issues) (unmeasured)
file: `benchmarking/run_eval.py`
> │    ├── Context Management
> │    │   ├── Context Handling Failures (includes window overflow and state tracking or forgetting important context)
> │    │   └── Resource Abuse (Called the tool excessively due to memory issues)

### 4. technique: Judge outputs are scored by span-location accuracy, joint location+category accuracy, weighted F1 over categories, and Pearson correlation of 0-5 rubric scores against human labels
file: `benchmarking/calculate_scores.py`
> # Calculate location-category joint accuracy
>     common_pairs = set(gt_loc_cat_pairs).intersection(set(gen_loc_cat_pairs))
>     joint_accuracy = len(common_pairs) / len(set(gt_loc_cat_pairs)) if gt_loc_cat_pairs else 0
file: `benchmarking/calculate_scores.py`
> weighted_f1 = f1_score(all_y_true_array, all_y_pred_array, average='weighted', zero_division=0)
file: `benchmarking/calculate_scores.py`
> corr, p_value = pearsonr(gt_reliability_scores, gen_reliability_scores)
file: `benchmarking/run_eval.py`
> "reliability_score": 3, # The reliability score of the system (0-5)

### 5. instance: Whole traces are passed to the judge untruncated; a trace that overflows the context window is recorded as an empty output rather than chunked, so long traces count as misses (unmeasured)
file: `benchmarking/run_eval.py`
> except ContextWindowExceededError as e:
>         print(
>             f"Context window excceded for trace: {file_path}: {e}. Creating empty output file."
>         )
>         response = "Context window exceeded. No output generated."
