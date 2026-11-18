---
name: Adaptive eval item choice adds little beyond a good prior
aliases: [adaptive testing, computerized adaptive testing]
kind: tradeoff
parent: null
hubs:
  - {hub: wasted-model-calls, role: primary}
  - {hub: misleading-scores, role: also}
relations:
  - {to: cost-beside-accuracy, type: supports, why: "an adaptive scheme earns its machinery only against random or uniform selection at the same budget"}
status: dropped
demoted_to: adaptive-eval-gain-is-early
---
In agent evaluation, a predicted ability prior saved about the first ten items; methods converged by about 40, with no reliable adaptive gain over uniform sampling. Whether random selection catches up varies by study; weigh the machinery against that.

## Implementations
- notes/items/arxiv-org-abs-2604-00594.md: computerized adaptive testing picks the next task by Fisher information with a predicted ability as prior
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking argues an item's value depends on the model's ability, so easy items say nothing about a strong model and informative items sit near its ability (unmeasured rationale)
- bound: notes/items/arxiv-org-abs-2509-11106.md: adaptive selection saves money only when each item is a model call; when grading every item is cheap and variance comes from run-to-run noise, it saves almost nothing (the note's inference)
- bound: notes/items/gh-allenai-fluid-benchmarking.md: a 2PL fit needs many subjects per item, and adaptive choice reorders items per subject, which breaks fixed evaluation splits; where grading every item is cheap it saves nothing (the note's reasoning, unmeasured)

## History
- 2026-11-17 b76: created from the agentic-benchmark IRT paper; no idea covered adaptive selection of eval items
- 2026-11-17 b79: refined twice with Fluid Benchmarking; fisher-information-item-selection (technique) and fluid-beat-random-at-100-items (evidence-) attached; statement reworded: random catching up within tens of items is no longer asserted as settled
- 2026-11-17 b79: refined with the fluid-benchmarking repo (bound line); statement unchanged
- 2026-11-17 f-b76: statement reworded (verifier b76, logs 11731, 11755): the early saving is present before any item is chosen, so it is credited to the ability prior; uniform-query-competitive shows no adaptive rule beat uniform
- 2026-11-17 m-b79: union merge kept both lanes' statements (b79 and f-b76 reworded the same one); joined into one: f-b76's credit to the prior and no adaptive gain, b79's study-dependent catch-up after fluid-beat-random-at-100-items
- 2026-11-17 f-m-b79: statement reworded (verifier m-b79, log 12644): the m-b79 join had dropped f-b76's sourced 'methods converged by about 40'; restored, and 'within tens of items' trimmed instead
- 2026-11-18 c: demoted to finding adaptive-eval-gain-is-early on cost-beside-accuracy: Statement is a measured result ("saved about the first ten items; methods converged by about 40, with no reliable adaptive gain over uniform sampling"), not a rule; it supports cost-beside-accuracy's "compare it with simple baselines given the same budget".
