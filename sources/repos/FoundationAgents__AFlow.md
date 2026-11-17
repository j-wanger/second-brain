---
repo: FoundationAgents__AFlow
url: https://github.com/FoundationAgents/AFlow
commit: 3f457218fc716093fe53f6df8a5d5e6379d66346
studied: 2026-11-16
files_read: [README.md, benchmarks/README.md, benchmarks/benchmark.py, scripts/optimizer.py, scripts/evaluator.py, scripts/operators.py, scripts/prompts/optimize_prompt.py, scripts/prompts/prompt.py, scripts/optimizer_utils/data_utils.py, scripts/optimizer_utils/experience_utils.py, scripts/optimizer_utils/convergence_utils.py, scripts/optimizer_utils/evaluation_utils.py, workspace/MATH/workflows/results.json, workspace/MATH/workflows/processed_experience.json]
---
AFlow is the code for an ICLR 2025 paper that searches for agentic workflows automatically: workflows are Python code built from LLM "operators", and an optimizer LLM edits them one change at a time inside a Monte Carlo tree search variant, scoring each edit on a validation set. The README's results are only in images, so this note has no findings.

## Items

### 1. idea: Represent an agent workflow as code and let an LLM search over edits to it, scored on a validation set, instead of hand-designing it
file: `README.md`
> AFlow is a framework for automatically generating and optimizing Agentic Workflows. It uses Monte Carlo tree search in a code-represented workflow space to find effective workflows, replacing manual development with machine effort.

### 2. technique: Parent workflow chosen from top rounds (round 1 always kept) by mixing uniform (weight 0.3) with a softmax over score×100 (alpha 0.2), balancing exploration and exploitation
file: `scripts/optimizer_utils/data_utils.py`
> DEFAULT_ALPHA = 0.2
>     DEFAULT_LAMBDA = 0.3
file: `scripts/optimizer_utils/data_utils.py`
> result = []
>         if 1 in unique_rounds:
>             result.append(unique_rounds[1])
file: `scripts/optimizer_utils/data_utils.py`
> scores = [item["score"] * 100 for item in sorted_items]
file: `scripts/optimizer_utils/data_utils.py`
> mixed_prob = lambda_ * uniform_prob + (1 - lambda_) * score_prob

### 3. technique: Every edit is recorded as experience (parent, modification, score before/after, succeeded); past edits on that parent are injected into the optimizer prompt and an exact repeat of one is rejected and regenerated
file: `scripts/optimizer_utils/experience_utils.py`
> return {
>             "father node": sample["round"],
>             "modification": modification,
>             "before": sample["score"],
>             "after": None,
>             "succeed": None,
>         }
file: `scripts/optimizer_utils/experience_utils.py`
> experience += f"-Absolutely prohibit {value['modification']} (Score: {value['score']})\n"
file: `scripts/optimizer.py`
> # If `check` is True, break the loop; otherwise, regenerate the graph
>             if check:
>                 break
Note: the formatter labels successful past modifications "Absolutely prohibit" as well, so the prompt forbids repeating both successes and failures; the duplicate check is exact string match only.

### 4. technique: Optimizer is limited to one small change per step (one detail, at most 5 lines) and is shown 3 randomly sampled failure logs (question, right answer, model output, extracted output) of the parent
file: `scripts/prompts/optimize_prompt.py`
> First, provide optimization ideas. **Only one detail point can be modified at a time**, and no more than 5 lines of code may be changed per modification—extensive modifications are strictly prohibited to maintain project focus!
file: `scripts/optimizer_utils/data_utils.py`
> DEFAULT_LOG_SAMPLES = 3
file: `benchmarks/benchmark.py`
> log_data = {
>             "question": problem,
>             "right_answer": expected_output,
>             "model_output": prediction,
>             "extracted_output": extracted_output,
>             "extract_answer_code": extract_answer_code,
>         }

### 5. technique: Each candidate workflow is run 5 times on the validation split and averaged; the held-out test split is used only in a separate test mode
file: `scripts/optimizer.py`
> validation_rounds: int = 5,
file: `scripts/optimizer_utils/evaluation_utils.py`
> return sum_score / validation_n
file: `scripts/evaluator.py`
> return f"{base_path}_test.jsonl" if test else f"{base_path}_validate.jsonl"

### 6. technique: Optional early stop: mean of the top-3 round scores is tracked; search stops when its change stays within z·σ for 5 consecutive rounds
file: `scripts/optimizer_utils/convergence_utils.py`
> def check_convergence(self, top_k=3, z=0, consecutive_rounds=5):
file: `scripts/optimizer_utils/convergence_utils.py`
> if abs(delta_y) <= z * sigma_delta_y:
>                     convergence_count += 1
Note: with the default z=0 the condition only holds when the top-3 mean does not change at all.

### 7. technique: LLM-as-selector ensemble shuffles candidate order and re-asks 5 times, taking the majority pick, to counter position bias
file: `scripts/operators.py`
> def __init__(self, llm: AsyncLLM, name: str = "MdEnsemble", vote_count: int = 5):
file: `scripts/operators.py`
> for _ in range(self.vote_count):
>             shuffled_solutions, answer_mapping = self.shuffle_answers(solutions)
file: `scripts/operators.py`
> most_frequent_index = Counter(all_responses).most_common(1)[0][0]

### 8. technique: Test operator runs public tests and on failure feeds the error or failing case back for reflection and a rewrite, up to 3 loops
file: `scripts/operators.py`
> async def __call__(self, problem, solution, entry_point, test_loop: int = 3):
file: `scripts/prompts/prompt.py`
> Given a code problem and a python code solution which failed to pass test or execute, you need to analyze the reason for the failure and propose a better code solution.: 
