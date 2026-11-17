---
repo: ynulihao__LLMRouterBench
url: https://github.com/ynulihao/LLMRouterBench
commit: 811df08b1b37646064eeb8cb6acfd498bf99885a
studied: 2026-11-16
files_read: [README.md, data_collector/README.md, common/cache/key_generator.py, baselines/AvengersPro/README.md, baselines/AvengersPro/balance_cluster_router.py, baselines/AvengersPro/simple_cluster_router.py]
---
A benchmark and framework for LLM routing (picking a model per query): standardized per-query outputs, scores and costs for 33 models over 21 datasets, plus adapters for 10 routing baselines. Relevant to keeping agents cheap by sending each step to the cheapest adequate model.

## Items

### 1. finding: Across 10 routers, top methods reach up to 4% PerfGain over the best single model and 31.7% CostSave at its accuracy; some routers, including OpenRouter, fail to beat the best single model.
file: `README.md`
> Top methods achieve up to 4% PerfGain and 31.7% CostSave. However, some routers (including commercial ones like OpenRouter) fail to outperform the Best Single. Avengers-Pro dominates the Pareto frontier with near-zero ParetoDist.
file: `README.md`
> **33 models | 21+ datasets | 10 routing algorithms | 400K+ instances | ~1.8B tokens**
limits: performance-cost setting uses 13 flagship models on 10 datasets; comparisons are against GPT-5 per the figure caption; full numbers are only in images and the paper; seeds/trials not stated in the README.

### 2. finding: Leading routers perform about the same and close to a per-dataset oracle, so routing gains mostly come from coarse domain structure; a large gap to the per-query oracle remains from model-recall failures.
file: `README.md`
> The proximity to **Dataset Oracle** (which selects the best model per dataset, shown as hatched bars) suggests that routing gains largely stem from capturing coarse-grained domain structure. However, a significant Gap@O remains due to **model-recall failures**—when only a few models answer correctly, routers often fail to select them.
limits: performance setting, 20 lightweight ~7B models on 15 datasets; observed outcome stated qualitatively with figures; numbers in images/paper only.

### 3. finding: Avengers-Pro (embed, cluster, route by performance-efficiency score) over 8 models and 6 benchmarks: +7% accuracy over GPT-5-medium at α=0.25, 90% of its performance at 63% lower cost, equal accuracy at 27% lower cost.
file: `baselines/AvengersPro/README.md`
> - ¹ *α=0.25*: With **7%** performance gain over GPT-5-medium
> - ² *α=0.39*: Reaches 90% of GPT-5-medium's performance at **63%** lower cost
> - ³ *α=0.53*: Matches GPT-5-medium's average accuracy while cutting cost by **27%**
file: `baselines/AvengersPro/README.md`
> | ***Avengers-Pro* (α=0.25)¹** | 29.33 | 67.00 | 10.00 | 76.53 | 53.60 | 72.89 | 51.56 | $9.69 |
file: `baselines/AvengersPro/README.md`
> The **Avengers-Pro** embeds and clusters incoming queries, then routes each to the most suitable model based on a performance-efficiency score. Across 6 challenging benchmarks and 8 leading models—including GPT-5-medium, Gemini-2.5-pro, and Claude-opus-4.1—the **Avengers-Pro** achieves state-of-the-art results:
limits: 6 benchmarks, 8 models; the table shows α=0.25 averaging 51.56 vs GPT-5-medium 62.25, which contradicts the "+7% at α=0.25" footnote (α=1 gives 66.66, about +7%), so footnote labels look misassigned; GPT-5-chat has no τ²-bench score; trials not stated.

### 4. technique: Per-cluster model ranking by weighted sum of min-max normalized accuracy and inverted normalized cost, with models under a minimum accuracy threshold scored zero.
file: `baselines/AvengersPro/balance_cluster_router.py`
>         # Combine normalized performance and cost with weights
>         balance_score = performance_weight * normalized_accuracy + cost_sensitivity * cost_score
file: `baselines/AvengersPro/balance_cluster_router.py`
>                 # Apply minimum accuracy threshold
>                 if metrics.accuracy >= self.config.min_accuracy_threshold:
>                     balance_scores[model_name] = balance_score
>                 else:
>                     balance_scores[model_name] = 0.0  # Exclude models below threshold

### 5. technique: LLM-call cache keyed by a hash of the canonical JSON (sorted keys) of only whitelisted request parameters, used for cost reduction, resumable runs and re-scoring without re-calling models.
file: `common/cache/key_generator.py`
>         # Only keep parameters specified in cached_parameters, excluding None values
>         filtered = {k: payload[k] for k in self.cached_parameters
>                    if k in payload and payload[k] is not None}
file: `common/cache/key_generator.py`
>         encoded_body = json.dumps(
>             filtered, separators=(",", ":"), sort_keys=True, ensure_ascii=False
>         ).encode()
file: `data_collector/README.md`
> | **cache** | `enabled` | MySQL caching for cost reduction, resumable runs, and evaluator iteration |
