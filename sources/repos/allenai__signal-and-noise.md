---
repo: allenai__signal-and-noise
url: https://github.com/allenai/signal-and-noise
commit: 48fbb348f4f0606ae8d75afca80e8abc6c5ea1e2
studied: 2026-11-16
files_read: [README.md, .gitattributes, snr/metrics.py, snr/snr_simple.py, snr/snr_variants.py, snr/constants/smooth.py, snr/ladder_wrapper.py, snr/autobencher/README.md, snr/autobencher/autobench/prompts/wiki.py]
---
Code and data for an AI2 paper that scores language-model benchmarks by their signal-to-noise ratio (how well they separate models versus how much they jitter between training checkpoints) and tests interventions that raise it. The analysis notebooks are Git LFS pointers in this clone, so the paper's correlation results are not readable here; only the README's example output carries numbers.

## Items

### 1. idea: Judge an eval by its signal-to-noise ratio before trusting it: the spread it produces between models, divided by how much one model's score moves across neighbouring checkpoints.
file: `README.md`
> Our work studies the ratio between *signal*, a benchmark's ability to separate models; and *noise*, a benchmark's sensitivity to random variability during training steps. 

### 2. technique: SNR = (max pairwise score gap across models / mean score) divided by (std of one model's checkpoint scores / their mean).
file: `snr/metrics.py`
> def signal_to_noise_ratio(signal_scores: np.ndarray, noise_scores: np.ndarray) -> float:
>     """
>     signal = max_{j,k} |m_j - m_k| / m̄
>     noise = σ_m / m̄
>     snr = signal / noise
>     """
>     dispersion = np.max([np.abs(mj - mk) for mj in signal_scores for mk in signal_scores])
>     signal = dispersion / np.mean(signal_scores)
>     noise = np.std(noise_scores) / np.mean(noise_scores)
>     snr = signal / noise
>     return snr

### 3. technique: Decision accuracy: the fraction of model pairs whose ordering on the cheap (small-scale) run agrees with their ordering at the target scale.
file: `snr/metrics.py`
> def decision_acc_fast(scores_small: np.ndarray, scores_target: np.ndarray) -> float:
>     scores_small = np.array(scores_small)
>     scores_target = np.array(scores_target)
>     small_diffs = scores_small[:, np.newaxis] > scores_small[np.newaxis, :]
>     target_diffs = scores_target[:, np.newaxis] > scores_target[np.newaxis, :]
>     mask = np.triu(np.ones_like(small_diffs), k=1).astype(bool)
>     agreements = (small_diffs == target_diffs)[mask]
>     return np.mean(agreements)

### 4. technique: Noise is estimated from the tail of a single training run: the final 30 checkpoints for large models, the final 5 checkpoints per data mix for small ones.
file: `snr/snr_simple.py`
>     # numpy array of final 5 scores in shape (mix, checkpoint)
>     scores_arr = np.array(
>         [lst[-5:] for lst in scores_df.groupby("mix")["primary_score"].apply(list)]
>     )
file: `snr/snr_simple.py`
>     noise = list(noise_df.sort_values("step")["primary_score"])[-30:]

### 5. finding: Benchmarks differ widely in how well small-scale results predict larger-scale rankings: decision accuracy at 150M runs from 40% (gsm_symbolic_p2) to 93% (arc_easy); 13B SNR runs from 37.8 (openbookqa) to 242.1 (hellaswag).
file: `README.md`
> | Task                | 150M     | 300M     | 750M     | 7B      | 13B     | 150M | 300M | 750M | 1B    | 7B   | 13B   | 32B  |
file: `README.md`
> | arc_easy            | 93%      | 95%      | 78%      | 4.0%    | 5.5%    | 3.4  | 3.3  | 3.4  | 22.6  | 19.0 | 169.8 | 16.9 |
file: `README.md`
> | gsm_symbolic_p2     | 40%      | 61%      | 43%      | 62.9%   | 74.7%   | 4.4  | 4.8  | 3.7  | 8.6   | 17.9 | 50.8  | 14.9 |
> | hellaswag           | 74%      | 83%      | 82%      | 1.1%    | 0.1%    | 4.4  | 4.6  | 4.8  | 101.8 | 81.2 | 242.1 | 21.8 |
file: `README.md`
> | openbookqa          | 65%      | 70%      | 63%      | 5.6%    | 2.6%    | 4.1  | 3.7  | 4.2  | 13.1  | 8.8  | 37.8  | 8.8  |
limits: the table is the "Example output" of `snr/snr_simple.py` on the released dataset, not a headline result; decision accuracy targets a 1B model; SNR above 1B uses OLMo-2 peteish runs as the noise model; the README states no correlation between SNR and decision accuracy (the notebooks that hold it are LFS pointers here).

### 6. technique: Raise a benchmark's SNR by keeping only its high-SNR subtasks: a config pins the MMLU subtasks and AutoBencher subjects chosen by subtask SNR.
file: `snr/constants/smooth.py`
> # Created from SNR subtask analysis
> SMOOTH_SUBTASKS = {
>     "mmlu": [
file: `README.md`
>    ├── smooth_subtasks.ipynb # (Sec. 5) Intervention: Filter subtasks by their SNR

### 7. finding: LLM-generated QA benchmark construction is cheap: each AutoBench KnowledgeQA command with gpt-4o-mini yields about 1.6K questions for about $0.50 (4M generated tokens), 33K questions in total.
file: `snr/autobencher/README.md`
> # Command for AutoBench KnowledgeQA (each produces ~1.6K questions for ~$0.50 or 4M generated tokens):
file: `snr/autobencher/README.md`
> To reproduce the construction of the 33K AutoBench dataset, use the following:
limits: none stated (approximate figures; question quality is not measured in this file).

### 8. instance: LLM-as-judge answer grading with explicit leniency rules (format-insensitive, broader entity accepted, any of several correct answers) and a short reason before a "## true/false" verdict. (unmeasured)
file: `snr/autobencher/autobench/prompts/wiki.py`
> COMPARE_ANSWERS_STR = """Your goal is to compare the prediction with the gold answer, and judge the correctness of the prediction. 
file: `snr/autobencher/autobench/prompts/wiki.py`
> You should output a short and succinct reasoning for the your correctness prediction. Then, you should output delimiter "##" and output "true" if the prediction is correct, and "false" if the prediction is incorrect.
