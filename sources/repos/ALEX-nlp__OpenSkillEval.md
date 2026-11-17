---
repo: ALEX-nlp__OpenSkillEval
url: https://github.com/ALEX-nlp/OpenSkillEval
commit: d0e109283eee79216284cdf09ee59bf63239fb13
studied: 2026-11-16
files_read: [README.md, agents/README.md, agent_configs/README.md, tools/runner/README.md, tools/runner/run_variants.py, tasks/scripts/load_case_to_dir.sh, tasks/ppt-generation/variants/ppt-generation-ppt-master/task.toml, entries/ppt-generation.txt, eval/dataviz-eval/README.md, tasks/data-visualization/scripts/evaluation/instruction.md]
---
Benchmark harness that holds the task fixed and swaps in community agent skill packs (or none) to measure whether skills change output quality and cost for coding-agent CLIs across 677 artifact-generation cases (charts, posters, slides, reports, web pages), judged by a VLM plus an eval agent.

## Items

### 1. finding: Community skills rarely help: in every family the worst skill scores below the no-skill baseline; only PPT (+0.20) and Poster (+0.16) best skills clear noise, the rest are within ±0.04, and no Data skill beats baseline.
file: `README.md`
> 🎯 **Headline.** In every family, *the worst skill drags scores below the no-skill baseline* — picking the wrong skill is strictly worse than skipping skills entirely. **PPT** and **Poster** are the only families where the best skill clears noise (+0.20, +0.16); the rest are within ±0.04 of baseline.
file: `README.md`
> **Data** is the only family where *no* skill clears baseline; the catalog's best is just a tie.
limits: scores are 1-5 rubric means from a VLM judge (default claude-opus-4-6) averaged over models; 82 to 195 cases per family and 4 to 8 skills per family; per-cell standard deviations are only in the paper; snapshot at release time.

### 2. finding: Across the leaderboard's model/agent-CLI pairs the top four overall scores sit within 0.09 points while per-case cost spreads 25×; the USD Pareto frontier is MiniMax M2.7, DeepSeek V4 Pro, Claude Sonnet 4.6, Claude Opus 4.6.
file: `README.md`
> The frontier is tight — top four within **0.09 points** — but real costs spread **25×** across the board. The USD Pareto frontier is **MiniMax M2.7 → DeepSeek V4 Pro → Claude Sonnet 4.6 → Claude Opus 4.6**; everything else is strictly dominated.
limits: each row is a (model, agent-CLI) pair, so model and harness are confounded (GLM, DeepSeek, MiniMax run through Claude Code); cost is a ratio computed from list token prices; snapshot at release time.

### 3. technique: Skill A/B harness: each case runs under variants that differ only in the mounted skill, with modes force-using, no-force and no-skill; force-using prepends a line naming the skill to the task instruction.
file: `tasks/scripts/load_case_to_dir.sh`
> # Modes:
> #   force-using  prepend a skill-reference paragraph to instruction.md
> #   no-force     leave instruction.md unchanged (default)
file: `tasks/scripts/load_case_to_dir.sh`
>     FORCE_LINE="**Follow the provided skill first** — Use the skill named \`${SKILL_NAME}\` as your primary workflow. Each skill has its own generation approach that produces higher-quality results. Leverage the skill's design system, templates, and rendering pipeline to maximize output quality."
file: `tools/runner/README.md`
> `*-no-skills` variants must be paired with `mode=no-skill`, and vice versa. The runner validates this at startup and exits with an error on any invalid combination.

### 4. technique: Two-stage grading: a separate eval agent reads the generating agent's trajectory and code to score data accuracy against ground-truth source data, while a VLM judge scores visual dimensions from the image; overall is the mean of 4 scores.
file: `tasks/data-visualization/scripts/evaluation/instruction.md`
> This is NOT a visual quality check. You are not looking at the image. You are reading the agent's code and reasoning about whether the data it fed into the chart matches the ground truth.
file: `eval/dataviz-eval/README.md`
> `overall = round(mean(4 dim scores), 2)`. The three VLM dimensions run in parallel via `ThreadPoolExecutor` with `--max-workers` (default `4`) and up to 3 retry rounds per dimension on failure.
