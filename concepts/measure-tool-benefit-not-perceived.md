---
name: "Measure whether an AI tool helps; do not take perceived speed-ups as measured"
aliases: [perceived speedup, self-reported productivity]
kind: principle
parent: null
theme: evaluation
hubs:
  - {hub: misleading-scores, role: primary}
relations:
  - {to: "grade-by-world-evidence", type: "supports", why: "reports can provide evidence of experience or recorded observations; perceived speed alone does not establish actual productivity or causal savings, whose claims need suitable supporting evidence"}
---
Whether an AI tool speeds up its users needs a credible comparison; randomized comparisons are one option, other justified comparisons another. Reports are evidence of experience, but perceived speed-ups can be wrong in sign.

## Implementations
- notes/items/arxiv-org-abs-2507-09089.md: METR randomized 246 issues between AI-allowed and AI-disallowed for 16 experienced maintainers; the measured slowdown contradicted developers' forecasts and their beliefs afterwards
- notes/items/arxiv-org-abs-2602-14690.md: a census of 2,853 repositories finds context files in 90.6%, but measures presence, not effect; adoption shows what is cheap to write, not what helps (the note's reading)
- sources/repos/anthropics__skills.md: prompt-audit.md: probe behaviour before and after removing an instruction on a scratch copy; asking the model whether it needs the instruction is not a measurement (unmeasured)
- sources/repos/fallow-rs__fallow.md: runs return a token an agent passes to its follow-up run, so the tool can measure whether the follow-up work improved findings; agents may not enable telemetry themselves (unmeasured)
- sources/repos/withmartian__code-review-benchmark.md: the methodology says in-the-wild review-bot data has no counterfactual and tool adoption tracks repository traits, so tool-to-tool and model-versus-harness comparisons, and undeployed tools, stay in the offline benchmark (unmeasured)
- sources/web/arxiv-2410-12944.md: Google randomized 96 full-time engineers between with and without 2024-era AI features on one enterprise task and timed them; best estimate about 21% shorter, with a large confidence interval, the opposite sign to METR's early-2025 result

## History
- 2026-11-16 b62: created from METR's early-2025 developer RCT; no idea covered judging an AI tool's value by measurement rather than user perception
- 2026-11-17 b80: refined with the agent-configuration census; statement unchanged
- 2026-11-17 b83: review-bot-slowed-closure (evidence+) attached from the Beko case study; statement unchanged
- 2026-11-17 b114: Implementations line from the anthropics/skills repo study; statement unchanged
- 2026-11-17 b125: refined with the fallow repo study; statement unchanged
- 2026-11-24 b182: refined with the withmartian code-review-benchmark repo study; statement unchanged
- 2026-11-24 b183: refined with Google's enterprise RCT; transcript-time-savings-upper-bound (technique) attached from METR's transcript note; statement unchanged
- 2026-11-27 evaluation closeout: statement and display name revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-idea-rewordings-2026-11-27.md); relation why (to grade-by-world-evidence) revised per evaluation/8 (sources/owner/2026-11-27-walkthrough-evaluation-8-real-use-and-human-effort.md; review/evaluation-8-metadata-2026-11-27.json); Atlas recording at the evaluation theme closeout.
