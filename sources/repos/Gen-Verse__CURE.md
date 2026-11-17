---
repo: Gen-Verse__CURE
url: https://github.com/Gen-Verse/CURE
commit: 24f37c295231e460ca17d1a26a15815471476f53
studied: 2026-11-16
files_read: [README.md, optimization/readme.md, optimization/reward.py, optimization/optimization_config.py, optimization/execute.py, evaluation/readme.md, evaluation/eval.py]
---
CURE is a reinforcement learning training and evaluation codebase (NeurIPS 2025) that trains one LLM as both a code generator and a unit-test generator, using each role's outputs to reward the other. It also ships a best-of-N evaluation harness where generated tests pick among generated code.

## Items

### 1. technique: Generated tests are rewarded by how well they separate the policy's own correct and incorrect code samples, so the tester needs no ground-truth code
file: `optimization/reward.py`
> correct_code_table = all_case_table_i[correct_code_list, :].copy()
>         index_list = np.where(np.all(correct_code_table, axis=0))[0].tolist()
>         reward_sign = -np.ones(correct_code_table.shape[1], dtype=float)
>         reward_sign[index_list] = 1
file: `optimization/reward.py`
> if post_stage == False:
>                     mean_p01 = np.mean(~wrong_code_correct_case_table, 0)
>                 else:
>                     mean_p01 = (~np.any(wrong_code_correct_case_table, axis=0)).astype(float)
file: `README.md`
> Crucially, the unit tester requires no ground-truth code in the training data—it automatically learns from the coder’s mistakes during the RL rollout process.

### 2. technique: Code reward is the fraction of ground-truth tests passed, z-normalised within each task's sample group; groups with zero variance are dropped
file: `optimization/reward.py`
> def normalize_reward(reward_arr):
>     if np.all(reward_arr == 1) and enable_efficient:
>         return reward_arr
>     mean = np.mean(reward_arr)
>     std = np.std(reward_arr)
>     if std.item() == 0:
>         return None
>     return (reward_arr - mean) / std
file: `optimization/reward.py`
> code_reward = np.mean(all_test_table_i, 1)

### 3. technique: Best-of-N selection picks the candidate program that passes the most model-generated unit tests, then scores it on ground-truth tests
file: `evaluation/eval.py`
> case_table_i = all_case_table_i[:scale_num_code, :scale_num_case].copy()
>             test_table_i = all_test_table_i[:scale_num_code, :].copy()
>             best_code_index = np.sum(case_table_i, 1).argmax()
>             sub_test_table_i = test_table_i[best_code_index, :].copy()

### 4. technique: For long-CoT models, correct responses are rewarded for being shorter than the median correct length (clamped to 1000..8000 tokens) and wrong ones get the minimum
file: `optimization/reward.py`
> threshold = max(min(threshold, max_len_threshold), min_len_threshold)
>     length_reg_reward = np.zeros(len(reward_arr), float)
>     length_reg_reward[pos_list] = - pos_response_length + threshold
>     length_reg_reward[neg_list] = np.min(length_reg_reward).copy()
file: `optimization/optimization_config.py`
> # when enable_efficient = True, responses with length >= max_len_threshold enforce negative reward, responses with length <= min_len_threshold no need for length penalty
> max_len_threshold = 8000
> min_len_threshold = 1000

### 5. technique: The test-generation prompt tells the model to design an input it can handle reliably, derive the output step by step, and aim for tests that discriminate correct from incorrect code
file: `optimization/optimization_config.py`
> A good test example should be completely accurate and conform to the problem’s format requirements, while also possessing enough discriminative power to distinguish correct code from incorrect code.
> Before providing a test example, you must think carefully and reason step by step to derive an input and output you are very confident are correct. For example, start by designing an input you can reliably handle, then compute the output step by step. If you're unsure about the output, revise or re-design the input to ensure accuracy.

### 6. finding: Trained on 4.5K samples, the ReasonFlux-Coder models are reported to beat similarly sized Qwen, DeepSeek and Seed Coder; the 4B long-CoT model reaches 64.8% efficiency in unit test generation
file: `README.md`
> Trained on just 4.5 K samples, our [ReasonFlux-Coder models](https://huggingface.co/collections/Gen-Verse/reasonflux-coder-6833109ed9300c62deb32c6b) outperform similarly sized Qwen Coder, DeepSeek Coder and Seed Coder.
file: `README.md`
> We also release our Long-CoT model [ReasonFlux-Coder-4B](https://huggingface.co/Gen-Verse/ReasonFlux-Coder-4B), outperforming Qwen3-4B while achieving 64.8% efficiency in unit test generation.
limits: base models Qwen2.5-7B/14B-Instruct and Qwen3-4B; per-benchmark numbers only in a figure (figures/results.png); number of runs or seeds not stated; "efficiency" not defined in the README.

### 7. finding: A trained unit-tester model raises best-of-N accuracy for other models' code: ReasonFlux-Coder-4B as tester improved BoN for GPT-4o-mini and GPT-4.1-mini coders
file: `README.md`
> We apply ReasonFlux-Coder-4B as the unit tester and evaluate its effect when paired with GPT-series models as coders, to disentangle the effects of the long-CoT coders’ strong coding ability from the unit test generation ability. We find that ReasonFlux-Coder-4B improves the BoN accuracy of both GPT-4o-mini and GPT-4.1-mini.
limits: numbers only in a figure (figures/differentbon.png); BoN settings, datasets and number of runs not stated in the text.

### 8. finding: Using model-generated unit tests as the RL reward for Qwen2.5-14B-Instruct gave gains reported as comparable to ground-truth-labelled supervision on all three metrics
file: `README.md`
> We apply ReasonFlux-Coder-4B to generate unit tests as supervision for reinforcement learning training on the Qwen2.5-14B-Instruct model. Surprisingly, the resulting performance improvements are comparable to those achieved using ground-truth labeled supervision, across all three metrics: code generation accuracy, unit test accuracy, and BoN accuracy.
limits: one model (Qwen2.5-14B-Instruct); numbers only in a figure (figures/nolabel.png); "comparable" is the authors' word, no significance test or run count stated.

### 9. idea: A learned test generator is a reusable verifier: the same tester serves test-time selection, iterative agentic debugging, and as a reward model for RL
file: `README.md`
> The unit tester can be applied to test‐time scaling, agentic coding (iterative debugging and refinement), and even serve as a reward model for your coding LLM’s RL training (refer to our paper)!
