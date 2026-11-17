---
repo: felipemaiapolo__tinyBenchmarks
url: https://github.com/felipemaiapolo/tinyBenchmarks
commit: e9a8b1031b0340571beb6c9ca3a27891be09a8fd
studied: 2026-11-16
files_read: [README.md, tutorials/README.md, tinyBenchmarks/__init__.py, tutorials/utils.py, tutorials/anchor_points.ipynb]
---
Python package and tutorials for estimating an LLM's full-benchmark score from a 100-example subset, using item response theory (IRT) fitted on many prior models' per-example correctness.

## Items

### 1. idea: Benchmark cost can be cut by evaluating only a small set of informative "anchor" examples and predicting the full-benchmark score with a model fitted on earlier models' results
file: `README.md`
> All the datasets were obtained from our work "*tinyBenchmarks*: evaluating LLMs with fewer examples" by
> 1. Finding anchor points using IRT embeddings;
file: `tutorials/README.md`
> These anchor points are crucial for estimating the performance of new models on the test set.

### 2. technique: Fit a new model's ability theta by maximum likelihood on the 100 seen items, then blend observed accuracy with IRT-predicted accuracy on unseen items (p-IRT), and mix with the anchor-weighted estimate via a tuned lambda (gp-IRT)
file: `tinyBenchmarks/__init__.py`
> def evaluate(y_input, bench):
>     
>     number_of_examples = 100
file: `tinyBenchmarks/__init__.py`
>         data_part_IRTp = ((balance_weights*y)[seen_examples_sce]).mean()
>         irt_part = (balance_weights*item_curve(theta.reshape(1, A.shape[1], 1), A, B))[0, [unseen_examples_sce]].mean()
>         IRTp_lambd = number_of_examples/N_sce
>         IRT = (examples_weights[scenario]*y[seen_examples_sce]).sum()
>         IRTp = IRTp_lambd * data_part_IRTp + (1 - IRTp_lambd) * irt_part
>         IRTpp = optimal_lambdas[scenario]*IRT + (1-optimal_lambdas[scenario])*IRTp

### 3. finding: With 100-example tiny datasets, average score-estimation error on held-out LLMs is 0.010 to 0.029 across Open LLM Leaderboard scenarios and 0.012 to 0.020 on AlpacaEval 2.0; no estimator wins everywhere (IRT best on AlpacaEval 2.0)
file: `README.md`
> Please check our [HuggingFace community](https://huggingface.co/tinyBenchmarks) with tiny datasets, each one containing 100 examples. In that collection, you will find tiny versions of 
file: `README.md`
> We report in the following tables the average estimation error in the test set (using data from the paper) and standard deviation across LLMs.
file: `README.md`
> || IRT | p-IRT | gp-IRT |
> |--|--|--|--|
> | TruthfulQA | 0.013 (0.010) | 0.010 (0.009) | 0.011 (0.009) |
> | GSM8K | 0.022 (0.017) | 0.029 (0.022) | 0.020 (0.017) |
> | Winogrande | 0.022 (0.017) | 0.016 (0.014) | 0.015 (0.013) |
> | ARC | 0.022 (0.018) | 0.017 (0.014) | 0.017 (0.013) |
> | HellaSwag | 0.013 (0.016) | 0.015 (0.012) | 0.015 (0.012) |
> | MMLU | 0.024 (0.017) | 0.016 (0.015) | 0.016 (0.015) |
file: `README.md`
> | AlpacaEval 2.0 | 0.012 (0.015) | 0.020 (0.021) | 0.016 (0.016) |
file: `README.md`
> As we conduct 11-fold cross-validation (CV) with HELM Lite, the test set only contains three models, making the error estimate not meaningful.
limits: Random train/test split over models; each released dataset is the best of five random seeds on the test set (selection on test); HELM Lite test set has only three models so no error is reported; README warns newer lm-evaluation-harness versions "can create divergences with the numbers presented in the leaderboard".

### 4. instance: Subscenario balancing weights so each MMLU subject counts equally in the aggregate score, instead of weighting by item count (unmeasured)
file: `tinyBenchmarks/__init__.py`
>             balance_weights[subscenarios_position[scenario][sub]] = N_sce/(n_sub*n_i) 
