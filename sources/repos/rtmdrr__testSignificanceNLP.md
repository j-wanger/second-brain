---
repo: rtmdrr__testSignificanceNLP
url: https://github.com/rtmdrr/testSignificanceNLP
commit: c7302d015538944364b622eb860dd9fbee6d50ec
studied: 2026-11-16
files_read: [README.md, testSignificance.py]
---
A small Python 2.7 script implementing the paired significance tests from Dror et al. (ACL 2018) for comparing two systems' per-example scores on the same dataset; relevant to agent evaluation only as the statistics for claiming one configuration beats another.

## Items

### 1. idea: A claim that system A beats system B on an eval set should rest on a paired significance test over per-example scores, with the test chosen by the metric and a normality check on the score differences.
file: `README.md`
> In the paper we focus on the setup where the performance of two algorithms, A and B, applied on a dataset X, is compared using an evaluation measure M. When making such comparison, one should check for statistical significance of the differenece in performance between the two algorithms. The currect common practice in NLP states that if the difference in results is statistically significant then one can claim superiority of one algorithm over another.
file: `testSignificance.py`
>         shapiro_results = stats.shapiro([a - b for a, b in zip(data_A, data_B)])

### 2. technique: Paired permutation and bootstrap tests over per-example scores with R = max(10000, n/alpha) resamples; McNemar for binary pass/fail. The code shows defects: the permutation loop mutates the input lists in place, and the McNemar contingency count is miscounted.
file: `testSignificance.py`
>         R = max(10000, int(len(data_A) * (1 / float(alpha))))
>         pval = rand_permutation(data_A, data_B, len(data_A), R)
file: `testSignificance.py`
>         temp_A = data_A
>         temp_B = data_B
file: `testSignificance.py`
>         if (data_A[i] == 1 and data_B[i] == 0):
>             ABrw = ABrw + 1
>         if (data_A[i] == 0 and data_B[i] == 1):
>             ABwr = ABwr + 1
>         else:
>             ABww = ABww + 1
