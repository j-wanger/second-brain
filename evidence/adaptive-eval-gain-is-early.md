---
name: "Adaptive eval item choice adds little beyond a good prior"
kind: finding
attached_to:
  - {to: cost-beside-accuracy, as: evidence+}
cap_exempt: "2026-11-18 set on main: demoted idea adaptive-eval-gain-is-early, its lines kept verbatim"
---
In agent evaluation, a predicted ability prior saved about the first ten items; methods converged by about 40, with no reliable adaptive gain over uniform sampling. Whether random selection catches up varies by study; weigh the machinery against that.

## Sources

- notes/items/arxiv-org-abs-2604-00594.md: computerized adaptive testing picks the next task by Fisher information with a predicted ability as prior
- notes/items/arxiv-org-abs-2509-11106.md: Fluid Benchmarking argues an item's value depends on the model's ability, so easy items say nothing about a strong model and informative items sit near its ability (unmeasured rationale)
- bound: notes/items/arxiv-org-abs-2509-11106.md: adaptive selection saves money only when each item is a model call; when grading every item is cheap and variance comes from run-to-run noise, it saves almost nothing (the note's inference)
- bound: notes/items/gh-allenai-fluid-benchmarking.md: a 2PL fit needs many subjects per item, and adaptive choice reorders items per subject, which breaks fixed evaluation splits; where grading every item is cheap it saves nothing (the note's reasoning, unmeasured)
## History
- 2026-11-18 c: demoted from idea adaptive-eval-gain-is-early: Statement is a measured result ("saved about the first ten items; methods converged by about 40, with no reliable adaptive gain over uniform sampling"), not a rule; it supports cost-beside-accuracy's "compare it with simple baselines given the same budget".
