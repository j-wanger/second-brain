---
repo: ALEX-nlp__OpenSkillEval
url: https://github.com/ALEX-nlp/OpenSkillEval
commit: d0e109283eee79216284cdf09ee59bf63239fb13
studied: 2026-11-16
files_read: [README.md, agents/README.md, agent_configs/README.md, tools/runner/README.md, tools/runner/run_variants.py, tasks/scripts/load_case_to_dir.sh, tasks/ppt-generation/variants/ppt-generation-ppt-master/task.toml, entries/ppt-generation.txt, eval/dataviz-eval/README.md, tasks/data-visualization/scripts/evaluation/instruction.md, eval/ppt-eval/README.md, eval/report-eval/README.md, eval/webdesign-eval/README.md, eval/poster-eval/README.md, tasks/web-design/scripts/evaluation/instruction.md, tasks/report-generation/scripts/evaluation/instruction.md, eval/report-eval/code/vlm_judge_ext.py, eval/ppt-eval/code/vlm_judge_ext.py, eval/webdesign-eval/code/vlm_judge_ext.py, tasks/ppt-generation/shared/harness/test_outputs.py, tasks/data-visualization/shared/harness/test_outputs.py, agents/claude_code_ds.py, eval/dataviz-eval/scripts/pipeline.py]
deepened: 2026-11-16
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

### 5. technique: Behavioural QA eval agent for generated websites: it serves the site, finds elements from a described trigger (no hard-coded selectors), takes before/after screenshots, and its pass rates become weighted score dimensions next to VLM-judged ones.
file: `tasks/web-design/scripts/evaluation/instruction.md`
> 3. **Look at the page to find the element described by trigger** (do not hardcode CSS selectors — find elements like a real person would)
file: `tasks/web-design/scripts/evaluation/instruction.md`
> 4. **Judge interactions by actual effects** — DOM changes, modal appearances, content expansion, URL changes — any of these count as pass
file: `eval/webdesign-eval/README.md`
> | Navigation | stage1 `eval_report.json` pass-rate | 15 |
> | Interactions | stage1 `eval_report.json` pass-rate | 10 |
> | Data Display | stage1 `eval_report.json` pass-rate | 5 |
file: `eval/webdesign-eval/README.md`
> Pass-rate dimensions are normalized from `0-1` into the `1-5` scale. `overall` is the weighted mean (1-5); `overall_normalized = overall / 5`.

### 6. technique: Claim-level fidelity grading by a code-executing eval agent: it extracts numeric claims and conclusions from the generated report, recomputes them from the source CSV, and maps the verified fraction to fixed 1-5 bands (≥95% gives 5, <40% gives 1).
file: `tasks/report-generation/scripts/evaluation/instruction.md`
> 1. **Always write and run code** — do not guess or estimate. Compute actual values from the CSV.
file: `tasks/report-generation/scripts/evaluation/instruction.md`
> **Data Accuracy (1-5)**:
> - Count: correct_numbers / total_numbers_checked
> - 5: ≥95% correct
> - 4: ≥80% correct, core metrics all right
> - 3: ≥60% correct, some obvious errors
> - 2: ≥40% correct
> - 1: <40% correct or extensive fabrication
file: `tasks/report-generation/scripts/evaluation/instruction.md`
> 3. **Flag unsupported claims** — conclusions not traceable to data

### 7. technique: Rubrics partition defects so each is penalised in one dimension only: rendering flaws go to Design, a blank chart counts as missing content, overlapping-but-present text counts as complete, and completeness must check content, not headings.
file: `eval/ppt-eval/code/vlm_judge_ext.py`
> If rendering issues (truncated text, blank charts) cause information to be LOST, deduct proportionally to how much of the slide's message is affected. But if the core message still comes through despite minor visual flaws, do not over-penalize — visual polish is scored under Design.
file: `eval/ppt-eval/code/vlm_judge_ext.py`
> - A chart that renders blank or empty counts as MISSING content (deduct).
> - Text that is overlapping or hard to read but IS present counts as COMPLETE (do not deduct — visual issues are scored under Design).
file: `eval/report-eval/code/vlm_judge_ext.py`
> Do NOT just check if a section heading exists — verify that the actual content within each section fulfills what was asked.

### 8. technique: Preparing rendered artifacts for a VLM judge: disable chart animations, poll DOM/canvas/SVG fingerprints until stable, send a downscaled full-page overview (max 8000 px tall) plus native-resolution detail shots, and tell the judge which is which and that boundary cuts are capture artifacts; temperature 0.
file: `eval/report-eval/code/vlm_judge_ext.py`
>             # Try to disable chart entrance animations so we don't have to
>             # wait for them to finish.
file: `eval/report-eval/code/vlm_judge_ext.py`
>                         if ((ready && stableCount >= 3) || stableCount >= 8) {
file: `eval/report-eval/code/vlm_judge_ext.py`
> MAX_IMAGE_HEIGHT = 8000
file: `eval/report-eval/code/vlm_judge_ext.py`
>             "- Image 1 is a FULL-PAGE OVERVIEW (scaled down) — use it to assess "
>             "overall layout, chart type selection, and visual structure.\n"
>             f"- Images 2-{len(images)} are DETAIL SHOTS at native resolution — use "
>             "them to read chart labels, data values, annotations, and fine details.\n"
>             "Elements may appear cut off at page boundaries — this is a screenshot "
>             "artifact, not a problem with the report. Evaluate the report as a whole."
file: `eval/report-eval/code/vlm_judge_ext.py`
>                     temperature=0.0,

### 9. technique: A failed judge call voids the whole result file so an incremental re-run retries it, instead of recording a zero; but in the report judge a missing eval-agent report is scored 0 and still averaged into overall.
file: `eval/poster-eval/README.md`
> If any dimension fails, the entire `judge_result` is discarded so the next pipeline run retries it.
file: `eval/report-eval/code/vlm_judge_ext.py`
>         print(f"{_pfx}[ERROR] {vlm_failures}/{total_vlm_calls} VLM calls failed, skipping result output",
file: `eval/report-eval/code/vlm_judge_ext.py`
>     else:
>         results["data_accuracy"] = {
>             "score": 0,
>             "source": "missing",
>             "reason": "No agent eval_report.json provided.",
>         }
