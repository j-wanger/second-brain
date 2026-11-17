---
repo: Kaleidophon__deep-significance
url: https://github.com/Kaleidophon/deep-significance
commit: 531eb6298de31eb433687a75d47e36729e40dd63
studied: 2026-11-16
files_read: [README.md, paper/README.md, deepsig/aso.py, deepsig/sample_size.py]
---
A Python library for significance testing of stochastic model results (Almost Stochastic Order, bootstrap, permutation tests, Bonferroni correction, power analysis). It is not agent-specific, but it applies directly to comparing agent or prompt variants whose scores vary across seeds and runs.

## Items

### 1. idea: Do not declare one stochastic system better than another from a single score or the mean of a few runs; compare the score distributions from many runs, varying every source of randomness you can.
file: `README.md`
> conclusions are often drawn based on single performance scores. 
file: `README.md`
> few scores, **we often cannot 
> conclude that one model type or algorithm is better than another**.
file: `README.md`
>   Because this is usually infeasible in practice, Bouthilier et al. (2020) recommend to **vary all other sources of variation**
>   between runs to obtain the most trustworthy estimate of the "true" performance, such as data shuffling, weight initialization etc.

### 2. technique: Almost Stochastic Order returns eps_min, an upper bound on how much A's score distribution violates stochastic dominance over B, estimated by bootstrap (default 1000 iterations, confidence 0.95); no distributional assumption.
file: `deepsig/aso.py`
>     confidence_level: float = 0.95,
>     num_comparisons: int = 1,
file: `deepsig/aso.py`
>     num_bootstrap_iterations: int = 1000,
file: `README.md`
> Note that ASO **does not make any assumptions about the distributions of the scores**. 

### 3. finding: The authors report that the eps_min < 0.5 threshold has comparatively high Type I error and recommend checking eps_min < 0.2 and reporting eps_min with results.
file: `README.md`
> **tl;dr**: Use `aso()` to compare scores for two models. If the returned `eps_min < 0.5`, A is better than B. The lower
> `eps_min`, the more confident the result (we recommend to check `eps_min < 0.2` and record `eps_min` alongside 
> experimental results). 
file: `README.md`
> Type I error (false positives). Tests [in our paper](https://arxiv.org/pdf/2204.06815.pdf) have shown that a more useful threshold that trades of Type I and 
limits: the numbers of the supporting experiments are in the linked paper, not in the repo text; README says the threshold "might be" more useful and trades off Type I and Type II error between scenarios.

### 4. technique: Multiple comparisons (several datasets, model pairs) adjust ASO's confidence level by the number of comparisons; the code raises it by (1 - level)/M, which is milder than the README's "divide alpha by M" Bonferroni description.
file: `deepsig/aso.py`
>     if num_comparisons > 1:
>         confidence_level += (1 - confidence_level) / num_comparisons
file: `README.md`
> That is why we have to adjust our significance threshold <img src="svgs/c745b9b57c145ec5577b82542b2df546.svg?invert_in_darkmode" align=middle width=10.57650494999999pt height=14.15524440000002pt/> accordingly by dividing it by the number of comparisons,

### 5. technique: Bootstrap power analysis checks whether you have enough runs: lift all scores by 1.25x (sign-safe), resample both 5000 times, and report the fraction of significant tests; low power means collect more runs.
file: `deepsig/sample_size.py`
>     scalar: float = 1.25,
>     num_bootstrap_iterations: int = 5000,
file: `deepsig/sample_size.py`
>     # Instead of just multiplying, do this so that negative values are lifted as well and not amplified
>     scores_lifted = scores + abs(scores) * (scalar - 1)
file: `README.md`
> null hypothesis, when in fact it should actually be rejected. Usually, a power of ~ 0.8 is recommended (although that is

### 6. technique: To decide which system to spend extra runs on, compute how much each added run tightens the ASO estimate from the old and new sample sizes and spend runs where the gain is larger.
file: `deepsig/sample_size.py`
>     return sqrt((m_old + n_old) * m_new * n_new / (m_old * n_old * (m_new + n_new)))
file: `README.md`
> # Adding two runs to scores1 increases tightness of estimate by 1.15
> # But adding two runs to scores2 only increases tightness by 1.06! So spending two more runs on scores1 is better
