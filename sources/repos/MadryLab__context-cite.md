---
repo: MadryLab__context-cite
url: https://github.com/MadryLab/context-cite
commit: c11f8ace6e68ba0121b2e2f1f5c896da9e4156f4
studied: 2026-11-16
files_read: [README.md, context_cite/context_citer.py, context_cite/solver.py, context_cite/context_partitioner.py, context_cite/utils.py, data/attacks.json]
---
ContextCite: a library that attributes an LLM's generated response (or a span of it) back to the sentences of its context by ablating context sources and fitting a sparse linear surrogate.

## Items

### 1. technique: Context attribution by random ablation: split the context into sentences, build 64 masked contexts keeping each source with probability 0.5, and score the fixed response's token log-probs under each.
file: `context_cite/context_citer.py`
>         num_ablations: int = 64,
>         ablation_keep_prob: float = 0.5,
file: `context_cite/utils.py`
>     for seed in range(num_masks):
>         mask = _create_mask(num_sources, alpha, seed + base_seed)
>         masks[seed] = mask
>         prompt_ids = get_prompt_ids(mask=mask)
>         input_ids = prompt_ids + response_ids
file: `context_cite/context_partitioner.py`
>     def get_context(self, mask: Optional[NDArray] = None):
>         if mask is None:
>             mask = np.ones(self.num_sources, dtype=bool)

### 2. technique: A LASSO surrogate (alpha 0.01, standardized inputs) regresses the response's logit-probability on the ablation masks; its rescaled coefficients are the per-source attribution scores, and any response span can be attributed by slicing token positions.
file: `context_cite/solver.py`
>     def __init__(self, lasso_alpha: float = 0.01) -> None:
file: `context_cite/solver.py`
>         lasso = Lasso(alpha=self.lasso_alpha, random_state=0, fit_intercept=True)
>         # Pipeline is ((X - scaler.mean_) / scaler.scale_) @ lasso.coef_.T + lasso.intercept_
>         pipeline = make_pipeline(scaler, lasso)
>         pipeline.fit(X, Y)
>         # Rescale back to original scale
>         weight = lasso.coef_ / scaler.scale_
file: `context_cite/context_citer.py`
>         outputs = aggregate_logit_probs(self._logit_probs[:, ids_start_idx:ids_end_idx])
