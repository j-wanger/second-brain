---
repo: Joe-Hall-Lee__PSN-IRT
url: https://github.com/Joe-Hall-Lee/PSN-IRT
commit: 5cae95aced079ea510dc97f33d5e773121ee8812
studied: 2026-11-16
files_read: [README.md, train.py, models/PSN_IRT.py, results/dataset_analysis_rankings.csv, results/dataset_analysis.csv]
---
Code and outputs for an AAAI 2026 paper that fits a neural Item Response Theory model to LLM benchmark results to judge the quality of benchmark items and benchmarks.

## Items

### 1. technique: Grade benchmark items with a four-parameter IRT model fit on a model-by-item correct/incorrect matrix: per-item difficulty, discrimination, guessing floor c and feasibility ceiling d, P = c + (d - c)·sigmoid(a(θ - b)).
file: `train.py`
>         # Guessing parameter [0, 1]
>         c = torch.sigmoid(params[:, 2].unsqueeze(1))
>         d = torch.sigmoid(params[:, 3].unsqueeze(1))
>
>         logits = a * (theta - beta)
>         prob = c + (d - c) * torch.sigmoid(logits)
file: `README.md`
> - `data/combine.csv`: This is the unified binary response matrix used for training the PSN-IRT model. It contains the evaluation results of 12 LLMs on 11 benchmarks, totaling 41,871 items. The results were obtained using [OpenCompass](https://github.com/open-compass/opencompass). Each entry (i,j) in the matrix is 1 if model i answered item j correctly, and 0 otherwise.

### 2. finding: Across 11 benchmarks, ARC-C has the highest mean guessing rate (0.26208205931186446) and the lowest difficulty, ranking last overall (total rank 38); Chinese SimpleQA ranks first (total rank 21, guessing 0.060926961600999995).
file: `results/dataset_analysis_rankings.csv`
> Chinese SimpleQA,0.2655536853816667,1.4474432439533333,0.060926961600999995,0.70883831251,0.008877175451073305,0.000642541164588032,2.0,3.0,1.0,9.0,3.0,5.0,21.0
file: `results/dataset_analysis_rankings.csv`
> ARC-C,-1.1637198807661016,1.2821942474576271,0.26208205931186446,0.9480830818305085,0.004085060597430275,0.0005352561540838782,11.0,8.0,11.0,1.0,10.0,8.0,38.0
file: `results/dataset_analysis_rankings.csv`
> Dataset,Difficulty,Discrimination,Guessing Rate,Feasibility,LEH,Fisher Information,Difficulty_Rank,Discrimination_Rank,Guessing_Rank,Feasibility_Rank,LEH_Rank,Fisher Information_Rank,Total_Rank
file: `README.md`
> - `data/combine.csv`: This is the unified binary response matrix used for training the PSN-IRT model. It contains the evaluation results of 12 LLMs on 11 benchmarks, totaling 41,871 items. The results were obtained using [OpenCompass](https://github.com/open-compass/opencompass). Each entry (i,j) in the matrix is 1 if model i answered item j correctly, and 0 otherwise.
limits: 12 LLMs on 11 benchmarks (41,871 items), evaluated via OpenCompass, per the README; static LLM benchmarks, not agentic tasks; no seeds or variance stated.
