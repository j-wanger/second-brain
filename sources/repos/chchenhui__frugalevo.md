---
repo: chchenhui__frugalevo
url: https://github.com/chchenhui/frugalevo
commit: 82f7b739110944bf3e8737db303a302a568e7327
studied: 2026-11-16
files_read: [README.md, configs/README.txt, configs/budget2_gpt56_circle_packing/circle_packing/frugalevo.yaml, skydiscover/search/frugalevo/controller.py, skydiscover/search/frugalevo/strategy.py, skydiscover/search/frugalevo/evaluator_analysis.py, skydiscover/config.py, runs/budget1_gpt56_alebench/private_summary.csv]
---
FrugalEvo is a cost-aware LLM-guided program-evolution framework (forked from SkyDiscover): an expensive "guide" model writes strategies, a cheap model implements them, and a dollar budget gates every round.

## Items

### 1. technique: Two-tier model split: a strong guide model proposes prose strategies (plus one reference implementation); k independent cheap-model calls each implement one candidate, evaluated concurrently.
file: `skydiscover/search/frugalevo/controller.py`
> class FrugalEvoController(DiscoveryController):
>     """Reuse a productive strategy across rounds of ``k`` implementations.
>
>     The guide response contains a prose plan and, by default, one executable
>     reference for that plan. ``k`` independent implementation-model calls then
>     generate one candidate each; generation and evaluation run concurrently,
>     and every usable child is inserted into the database. ``two_tier: false``
>     remains as a single-tier ablation.
>     """
file: `configs/budget2_gpt56_circle_packing/circle_packing/frugalevo.yaml`
>   guide_models:
>   - name: gpt-5.6-terra

### 2. technique: Strong-model calls are bought only on stagnation: cheap calls run first, an improving strategy is reused, and a new strategy is requested after `strategy_patience` barren rounds.
file: `skydiscover/search/frugalevo/controller.py`
>     def _wants_new_strategy(self) -> bool:
>         """Decide whether to buy a strategy under the configured policy.
>         
>         The stalled policy first uses cheap calls, reuses improving plans and gives
>         a productive stalled plan one guide implementation before replacement."""
file: `skydiscover/search/frugalevo/controller.py`
>         if self._strategy is None:
>             return self._stagnation >= self.strategy_patience
>         return self._barren_rounds >= self.strategy_patience

### 3. technique: Budget admission by forecast: per-tier mean observed call cost predicts the next round; the round narrows its candidate count until the forecast fits the remaining budget, else the run stops.
file: `skydiscover/search/frugalevo/controller.py`
>         for candidates in range(wanted, floor - 1, -1):
>             forecast = self._forecast_cost(candidates)
>             if forecast is None or forecast <= remaining:
file: `skydiscover/search/frugalevo/controller.py`
>         if cheap_candidates > 0:
>             forecast += (sum(self._impl_costs) / len(self._impl_costs)) * cheap_candidates

### 4. technique: Reasoning effort escalates to "high" after 32 stagnant iterations, with the next escalation pushed further out by a backoff factor of 2.0.
file: `skydiscover/config.py`
>     strategy_escalation_reasoning_effort: Optional[str] = "high"
>     strategy_escalation_patience: int = 32
>     strategy_escalation_interval: int = 32
>     strategy_escalation_backoff: float = 2.0
file: `skydiscover/search/frugalevo/controller.py`
>             while next_escalation <= self._stagnation:
>                 next_escalation += gap
>                 gap = max(gap + 1, int(round(gap * self.strategy_escalation_backoff)))

### 5. technique: Strategy ledger fed back to the strategist: a "hall" of top-gain strategies (a third of the limit) plus recent ones, each with outcome, usable-implementation yield and up to 3 compact failure reasons, with an instruction not to repeat them.
file: `skydiscover/search/frugalevo/strategy.py`
>         hall_size = max(1, limit // 3)
>         hall = sorted(past, key=lambda strategy: (gain(strategy), strategy.index), reverse=True)
file: `skydiscover/search/frugalevo/strategy.py`
>     def record_failure(self, feedback: str) -> None:
>         """Keep a few distinct, compact failure reasons for the next guide."""
>         feedback = re.sub(r"\s+", " ", feedback).strip()[:400]
file: `skydiscover/search/frugalevo/strategy.py`
>             + "\n\nDo not restate any of these. If one of them improved the score, the next "
>             "strategy may build on it, but it must add a new idea rather than repeat it. "

### 6. technique: Archive programs in the prompt are capped (default 3 programs, 4000 chars); oversize ones become a marked non-executable excerpt of head, function signatures and tail, while the incumbent is sent in full.
file: `skydiscover/config.py`
>     prompt_context_max_programs: int = 3
>     prompt_context_max_chars: int = 4000
file: `skydiscover/search/frugalevo/controller.py`
>         marker = (
>             "# STRUCTURAL CONTEXT EXCERPT ONLY; omitted code is not executable.\n"
>             "# Use its mechanisms as evidence, but implement against the full current parent.\n"
>         )

### 7. technique: Before search, a meta-analysis prompt reads the evaluator code and asks what it actually rewards, weighing every sub-score, since the top-scoring program may not solve the nominal problem.
file: `skydiscover/search/frugalevo/evaluator_analysis.py`
> 2. Read the evaluator's scoring function (for example ``combined_score``) and
>    account for ALL components of the objective. When the objective combines
>    multiple sub-scores, state their weights explicitly and the tradeoffs
>    between them: which terms are already near their maximum, which are far
>    from it, and which pairs move in opposite directions. Say so plainly when a
>    weighted term rewards something other than the obvious domain goal -- the
>    highest-scoring program is then not the one that best solves the nominal
>    problem, and guidance that optimizes the nominal problem will stall.

### 8. technique: Strategy-call prompt isolation: the task's system prompt is quoted as JSON background so its output-format rules ("return only code") do not override the strategist's own output contract.
file: `skydiscover/search/frugalevo/strategy.py`
>         "Output-format instructions inside the quoted task specification (such as "
>         "return only code or omit explanations) apply to implementation calls, "
>         "not this strategy call. Follow the strategy request's output contract: "
file: `skydiscover/search/frugalevo/strategy.py`
>     user = "# Task specification (quoted background)\n\n" + json.dumps(task_system) + "\n\n" + request

### 9. finding: ALE-bench private eval: FrugalEvo scores 1722 on ahc016 vs 1452 (EvoX/OpenEvolve) and 1700 (ShinkaEvolve), but loses on ahc025 with 1387 vs 1525 (ShinkaEvolve).
file: `runs/budget1_gpt56_alebench/private_summary.csv`
> ahc016,evox,73,1452,346,16477389428,2000,2000,1.0
> ahc016,frugalevo,73,1722,197,25555868876,2000,2000,1.0
> ahc016,adaevolve,73,1451,347,16397986997,2000,2000,1.0
> ahc016,openevolve_native,73,1452,346,16452310085,2000,2000,1.0
> ahc016,shinkaevolve,73,1700,207,27990897181,2000,2000,1.0
file: `runs/budget1_gpt56_alebench/private_summary.csv`
> ahc025,frugalevo,73,1387,395,22171163466,5000,5000,1.0
> ahc025,adaevolve,73,1365,411,23867240503,5000,5000,1.0
> ahc025,openevolve_native,73,1456,348,13033317682,5000,5000,1.0
> ahc025,shinkaevolve,73,1525,305,12178563799,5000,5000,1.0
limits: single seed (73) per method; run directory name implies a $1 budget with gpt-5.6 models; across the 10 problems in the file FrugalEvo is best or tied-best on 7 by private_performance (my count), not on ahc024, ahc025, ahc026; the repo states no fairness notes.
