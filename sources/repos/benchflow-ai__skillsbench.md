---
repo: benchflow-ai__skillsbench
url: https://github.com/benchflow-ai/skillsbench
commit: f860ecf02ef53412a030f8661c83d644b739ff01
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, experiments/README.md, docs/agentbeats-scaling-comparison.md, docs/unit-test-guidelines.md, docs/harnesses/skill-invocation-surfaces.md, docs/skills-research/skill-pollution-trial-summary.md, docs/paper-figures/README.md, website/src/content/news/introducing-skillsbench.mdx, website/src/content/news/skillsbench-1-1.mdx, .agents/skills/task-review/goodtask-v2.md, experiments/scripts/run_opencode_daytona_ablation.py, experiments/scripts/run_benchflow_integration.py]
---
SkillsBench is a benchmark of containerised tasks with deterministic verifiers that measures how much agent "skills" (folders of instructions, scripts and references) change agent success, by running each task paired with and without curated skills across model-harness configurations. Note: the scripts in `docs/paper-figures/` plot synthetic placeholder data, so numbers drawn there were not taken; findings below come from the release posts.

## Items

### 1. finding: Across 18 model-harness configurations on 87 tasks (3 trials each), curated skills raised mean resolution rate from 33.9% to 50.5% (+16.6 points); every configuration improved, by +4.1 to +25.7 points.
file: `website/src/content/news/skillsbench-1-1.mdx`
> In the 18-configuration paper aggregate, all configurations have higher resolution rates with curated Skills. The mean resolution rate rises from **33.9%** to **50.5%** (**+16.6 points; 25.5% normalized gain**), with configuration-level gains from **+4.1** to **+25.7** points.
file: `website/src/content/news/skillsbench-1-1.mdx`
>   <figcaption>Construction and evaluation pipeline. Phase 1 combines contributor task submissions with a 2,014,000-Skill ecosystem snapshot. Phase 2 applies automated checks and human review. Phase 3 runs matched no-Skills and curated-Skills conditions with 3 trials per task across 18 configurations, producing 9,396 scored trajectories.</figcaption>
file: `website/src/content/news/skillsbench-1-1.mdx`
>   <figcaption>The agent stack and the paper aggregate: resolution rates across 18 model-harness configurations on the 87-task <SkillsBenchWord /> 1.1 roster. Bars show the no-Skills baseline plus curated-Skills lift; markers show 95% confidence intervals. OH = OpenHands, CC = Claude Code, GCLI = Gemini CLI.</figcaption>
limits: v1.1 paper aggregate (4 harnesses: Claude Code, Codex, Gemini CLI, OpenHands); 3 trials per task; deterministic verifiers; benchmark authors' own skills and tasks; 13 of 87 tasks have negative lift (see item 4); the paper-v1 snapshot (84 tasks, 7 configurations, 5 trials) reported a similar +16pp and is superseded.

### 2. finding: Self-generated skills (agent writes its own before solving) lowered resolution by 8.1, 11.3 and 11.5 points on three configurations, while curated skills added +18.2 to +24.8 on the same ones.
file: `website/src/content/news/skillsbench-1-1.mdx`
> Self-generated Skills change resolution rate by **-8.1 points** for Claude Code + Opus 4.7, **-11.3 points** for Codex + GPT-5.5, and **-11.5 points** for Gemini CLI + Gemini 3.1 Pro. Curated Skills add **+18.2** to **+24.8** points on the same configurations.
file: `website/src/content/news/introducing-skillsbench.mdx`
> 1. Models identify *that* domain-specific Skills are needed but generate imprecise procedures (e.g., "use pandas for data processing" without specific API patterns)
> 2. For high-domain-knowledge tasks, models fail to recognize the need for specialized Skills entirely
limits: only three dedicated-harness configurations; failure-mode explanation is from the paper-v1 trajectory analysis, where self-generated skills gave "only marginal improvement" rather than a loss.

### 3. finding: Less skill content can help more: lift is +19.0 with 2-3 skills but +10.1 with 4+; by length, standard skills give +21.5 while comprehensive ones give +0.7.
file: `website/src/content/news/skillsbench-1-1.mdx`
> | 1 Skill | +18.0 |
> | 2-3 Skills | **+19.0** |
> | 4+ Skills | +10.1 |
file: `website/src/content/news/skillsbench-1-1.mdx`
> | Compact | +19.0 |
> | Standard | **+21.5** |
> | Detailed | +14.5 |
> | Comprehensive | +0.7 |
file: `website/src/content/news/introducing-skillsbench.mdx`
> - **Compact Skills** (+18.9pp delta) outperform **comprehensive documentation** (+5.7pp) by nearly 4x. Agents struggle to extract relevant information from lengthy Skills content.
limits: observational split of the paper aggregate by how many and how long the attached skills are (tasks are not randomised to skill counts or lengths); bucket sizes not stated in the post; v1 numbers from an earlier snapshot.

### 4. finding: Skills are not uniformly helpful: 13 of 87 tasks had negative lift in v1.1; in v1, 16 of 84 did, worst taxonomy-tree-merge at -39.3pp; domain lift ranged from +9.7 (Mathematics & OR) to +28.8 (Natural Science).
file: `website/src/content/news/skillsbench-1-1.mdx`
> Across tasks, 13 of 87 tasks have negative "Skill Lift" in the paper aggregate.
file: `website/src/content/news/introducing-skillsbench.mdx`
> At the task level, 16 of 84 evaluated tasks exhibit negative Skills effects. The worst cases include `taxonomy-tree-merge` (-39.3pp) and `energy-ac-optimal-power-flow` (-14.3pp). Blind Skills application is counterproductive - domain-specific deployment strategies are essential.
file: `website/src/content/news/skillsbench-1-1.mdx`
> | Natural Science | 14 | 42.0 | **70.8** | +28.8 |
file: `website/src/content/news/skillsbench-1-1.mdx`
> | Mathematics & OR | 8 | 45.7 | **55.4** | +9.7 |
limits: per-task lifts rest on 3 trials per condition (v1.1) or 5 (v1); domains hold 5 to 16 tasks; the authors' explanation (pretraining coverage) is a hypothesis, not tested.

### 5. finding: A weaker model with skills can beat a stronger one without: in v1, Haiku 4.5 with skills scored 27.7% versus Opus 4.5 without at 22.0%; in v1.1, GLM 5.1 with skills (58.4) beat Opus 4.8 without (45.7) on OpenHands.
file: `website/src/content/news/introducing-skillsbench.mdx`
> Claude Haiku 4.5 with Skills (27.7%) substantially outperforms Opus 4.5 *without* Skills (22.0%). A smaller, cheaper model augmented with the right procedural knowledge can match or exceed a larger model operating without guidance. This has significant implications for cost-effective deployment.
file: `website/src/content/news/skillsbench-1-1.mdx`
> | GLM 5.1 with Skills vs. Opus 4.8 without Skills | OpenHands · Opus 4.8: 45.7 | OpenHands · GLM 5.1: **58.4** |
limits: selected comparisons from the public leaderboard, chosen by the authors; single benchmark; cost is not measured in these comparisons (the v1 post asserts cost implications without numbers).

### 6. finding: Agents given skills do not always use them: skill invocation rate across configurations ranged from 46% to 99% (Codex + GPT-5.5 at 99%), and some failed runs did invoke the skill.
file: `website/src/content/news/skillsbench-1-1.mdx`
> Invocation rates range from **46%** to **99%**. Codex + GPT-5.5 is at **99%**, OpenHands + GPT-5.5 at **92%**, Gemini CLI + Gemini 3.1 Pro at **90%**, and OpenHands + Sonnet 4.6 at **89%**. Some failed runs still include a recorded Skill invocation.
limits: counts reads or invocations of task-specific skills only; harness-bundled skills excluded; counting depends on the harness exposing skill use in the trajectory (see item 8).

### 7. finding: No-skill baseline runs were contaminated: up to 15 no-skill trials received task skills (mounted paths or injected SKILL.md); trials 7, 8 and 12 succeeded with reward 1 while skill-assisted, inflating the baseline.
file: `docs/skills-research/skill-pollution-trial-summary.md`
> This note records trial-by-trial evidence that several **no-skill baseline**
> trials were contaminated with skill content. Before the build was changed to
> stop baking skills into the image, some no-skill trials still received task
> skills (via mounted skill paths or injected `SKILL.md` bodies), so their
> rewards do not reflect a clean no-skill condition.
file: `docs/skills-research/skill-pollution-trial-summary.md`
> Pollution most distorts the baseline when a *successful* no-skill trial was
> actually skill-assisted — trials 7, 8 and 12 (all reward 1) are the clearest
> examples.
file: `docs/skills-research/skill-pollution-trial-summary.md`
>   is counted as "any skill injection/invocation evidence", the contaminated set
>   is **15 trials**, not 14.
limits: the doc does not say which result set these trials belong to or what share of all trials they are; 5 of the 15 are "available-record only" (lower confidence); cause was skills baked into the image, since changed.

### 8. technique: Contamination audit for the no-skill arm: scan every trajectory JSONL for skill markers ("Base directory for this skill", skill paths, "invoked" fields), mark the trial failed, write a report, and refuse to resume a run that already has contamination.
file: `experiments/scripts/run_opencode_daytona_ablation.py`
> CONTAMINATION_MARKERS = (
>     "<skill_content",
>     "Base directory for this skill",
>     ".opencode/skills",
>     "/logs/agent/sessions/skills",
>     "availableSkills",
> )
file: `experiments/scripts/run_opencode_daytona_ablation.py`
>     contamination = contamination_for_jobs_dir(jobs_dir) if condition == "without-skills" else {}
file: `experiments/scripts/run_opencode_daytona_ablation.py`
>         raise SystemExit(f"No-skill contamination already exists in {run_root}; inspect contamination_report.json before resuming.")

### 9. idea: Whether skill use is measurable from a trajectory depends on the harness: if skills load through a tool call, use is countable; if they are injected as user-role text (Codex), trajectory-based counts under-count, especially implicit activations.
file: `docs/harnesses/skill-invocation-surfaces.md`
> OpenHands' new SDK flips the harness from worst-case (rebrand of microagents,
> keyword-trigger prompt injection, no audit signal) to tied-best for SkillsBench's
> measurement model. Codex remains an outlier — its skills are deliberately
> not tool calls, so reward-vs-skill-use analysis from trajectories alone
> under-counts it.
file: `docs/harnesses/skill-invocation-surfaces.md`
> | codex | grep user-role text for `<skill>` markers (misses implicit pattern triggers — those land in OTel `codex.skill.injected` only) | partial |

### 10. instance: Skill-leakage rules for benchmarks: skills must supply expertise, not the answer (no task-unique paths, oracle parameters, answer keys or test-mirroring logic), and the task prompt must not name the skills; verifiers check outcomes, not which tools were used. (unmeasured)
file: `.agents/skills/task-review/goodtask-v2.md`
> - Skill leakage: exact task paths, exact filenames or column names unique to the task, solver params copied from the oracle, complete solution functions, expected enums / answer keys, validation logic mirroring tests, hidden requirements absent from the task prompt, task-only workflows disguised as general advice, scripts importing the oracle or encoding task constants.
file: `AGENTS.md`
> - Never mention skill names in the task prompt
> - Skills must be generalizable and reusable, not task-specific
> - Tests verify outcomes, not process — don't check which tools were used

### 11. technique: Skill-discovery nudge as an experiment variable: integration runs pass `BENCHFLOW_SKILL_NUDGE` with modes name, description, full or off (default name) to every non-oracle agent run.
file: `experiments/scripts/run_benchflow_integration.py`
> DEFAULT_SKILL_NUDGE = "name"
> SKILL_NUDGE_CHOICES = ("name", "description", "full", "off")
file: `experiments/scripts/run_benchflow_integration.py`
>     if mode != "oracle" and skill_nudge != "off":
>         cmd.extend(["--agent-env", f"BENCHFLOW_SKILL_NUDGE={skill_nudge}"])
