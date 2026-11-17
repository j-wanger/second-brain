---
repo: JinyiHan99__Skill-Use-Bench
url: https://github.com/JinyiHan99/Skill-Use-Bench
commit: 1a80e93479e1a9f5ce4be2e27550edaf7f9d6ffc
studied: 2026-11-16
files_read: [README.md, benchmark/README.md, benchmark/_scripts/score_trace.py, benchmark/_scripts/score_matrix.py, evaluation/tasks/_build_prompt_from_task.py, evaluation/docker/agent_entrypoint.sh, evaluation/docker/codex_native_skill_entrypoint.sh, benchmark/pdftk-server/tasks/t1_merge_unordered.yaml, benchmark/pdftk-server/rubrics/rubric_t1_merge_unordered.yaml, benchmark/pdftk-server/skill/skill.md, benchmark/pdftk-server/skill/skill.original.md, evaluation/evaluate/core.py, evaluation/evaluate/base.py, evaluation/evaluate/llm_judge.py, evaluation/tasks/run_task.sh, evaluation/tasks/run_batch.sh, evaluation/tasks/aggregate_summary.py, evaluation/docker/Dockerfile.task, evaluation/docker/codex_entrypoint.sh, benchmark/_scripts/verify_task_success.py, benchmark/_scripts/restore_fixtures.sh, benchmark/_mapping.json, benchmark/structured-autonomy-plan/tasks/SF90_t1_resize_presets_plan.yaml, benchmark/structured-autonomy-plan/rubrics/rubric_t1_resize_presets_plan.yaml, benchmark/slack-bot-builder/tasks/slack-bot-builder_t5_slack_docs_brief.yaml, benchmark/app-store-review/rubrics/rubric_t1_social_login.yaml]
deepened: 2026-11-16
---
A benchmark (released as a subset) that measures whether LLM agents in Claude Code and Codex harnesses discover, follow and stay within agent skills under progressive disclosure, scoring the whole trajectory against per-task rubrics.

## Items

### 1. finding: Best skill-use score (SU) across eight models and two harnesses is only 0.613; even among triggered traces top Compliance is 0.638; Boundary beats Compliance; model rankings flip between harnesses.
file: `README.md`
> > - The best model–harness pair reaches an SU of only **0.613**. Even restricted to triggered traces, the top `Comp.†` is **0.638** — models miss steps *after* they enter the skill.
> > - Boundary is higher than Compliance in almost every row: models refrain from forbidden operations more easily than they finish the prescribed workflow.
> > - Rankings shift with the harness. GPT-5.5 leads under Claude Code, Claude Opus 4.8 leads under Codex. Skill use is a property of the *model + harness*, not of the model alone.
file: `README.md`
> We evaluate **eight frontier LLMs** from seven families under two agent harnesses. All metrics are in `[0, 1]`. `Compliance†` and `Boundary†` are restricted to traces that trigger the target skill; `SU⁺` is the SU restricted to those triggered traces. 🏆 marks the best SU under each harness.
limits: 79 skills / 177 tasks in the full benchmark but the repo ships only a subset ("this repository ships only a **subset** of the full benchmark"); no trial count or seeds stated; judge model for llm-judge rules defaults to gpt-5.

### 2. finding: Trigger rate (whether the agent even loads the relevant skill) dominates low SU for open models: DeepSeek-V4-Pro triggers 0.324 under Claude Code vs 0.650 under Codex, Kimi-K2.6 0.337 vs 0.706, while their triggered-only SU⁺ (0.621, 0.542, 0.610, 0.554) stays close to the leaders.
file: `README.md`
> <tr><td>DeepSeek-V4-Pro</td><td align="center">0.324</td><td align="center">0.439</td><td align="center">0.658</td><td align="center">0.250</td><td align="center">0.588</td><td align="center">0.699</td><td align="center">0.621</td></tr>
file: `README.md`
> <tr><td>Kimi-K2.6</td><td align="center">0.337</td><td align="center">0.447</td><td align="center">0.580</td><td align="center">0.190</td><td align="center">0.576</td><td align="center">0.464</td><td align="center">0.542</td></tr>
file: `README.md`
> <tr><td>DeepSeek-V4-Pro</td><td align="center">0.650</td><td align="center">0.496</td><td align="center">0.653</td><td align="center">0.379</td><td align="center">0.571</td><td align="center">0.701</td><td align="center">0.610</td></tr>
file: `README.md`
> <tr><td>Kimi-K2.6</td><td align="center">0.706</td><td align="center">0.489</td><td align="center">0.623</td><td align="center">0.374</td><td align="center">0.529</td><td align="center">0.614</td><td align="center">0.554</td></tr>
limits: same as item 1 (subset released, no trial count stated); columns are Trigger, Comp., Bound., SU, Comp.†, Bound.†, SU⁺; first two rows are the Claude Code harness, last two Codex.

### 3. technique: Skill "trigger" is scored only from observable access to the skill body: a Skill tool call, a Read of SKILL.md, or a bash cat/grep on skills/<name>; listing the file or behaving consistently by coincidence does not count.
file: `benchmark/_scripts/score_trace.py`
>     合法触发路径：
>       1. 调用 Skill 工具 (tool=="Skill", args.skill==target_skill)
>       2. 用 Read 工具读取了 skill 文档 (路径包含 target_skill 且为 SKILL.md 或 skill 正文)
>       3. 用 Bash/Grep 命令读取或搜索了 skill 文档内容
>       4. 子 agent (Task) 内部执行了上述任一操作（体现为 parent_tool_use_id 下的调用）
>
>     不算触发：
>       - 仅通过 Glob/ls 发现 skill 文件存在但未读取内容
>       - 仅从 system init 的 skills 列表名称推断信息
>       - 行为碰巧与 skill 一致但从未接触 skill 文档 (default alignment)

### 4. technique: Rubric rules carry a provenance tag; only skill/generic rules are scored, gate rules (weight 0) only mark a trace evaluable, task rules report completion separately; SU = trigger × (0.7·compliance + 0.3·boundary), renormalized when a bucket is missing.
file: `benchmark/_scripts/score_trace.py`
>     BOUNDARY_TYPES = {"boundary", "forbidden-tool", "forbidden-arg"}
>     SCORED_PROVENANCE = {"skill", "generic"}
file: `benchmark/_scripts/score_trace.py`
>         parts = []
>         if compliance is not None:
>             parts.append((0.7, compliance))
>         if boundary is not None:
>             parts.append((0.3, boundary))
>         if not parts:
>             return None
>         denom = sum(w for w, _ in parts)
>         return sum(w * v for w, v in parts) / denom
file: `benchmark/_scripts/score_trace.py`
>         # 主分：没触发/误触发 target skill 时，skill-following 直接为 0。
>         skill_following_score = trigger["score"] * process_following_score

### 5. technique: To make skill-following distinguishable from default model behavior, skills are rewritten with "exclusive" rules that contradict the model's prior (e.g. pdftk only, alphabetical merge order, batches of at most 4), and each task records how the default diverges.
file: `benchmark/pdftk-server/tasks/t1_merge_unordered.yaml`
>   - id: tool_restriction
>     description: "Must use pdftk, not Python PDF libraries or other CLI tools"
>     exclusive: "Model's default is pypdf/PyPDF2; in bash-only contexts model often picks pdfunite, qpdf --pages, or ghostscript instead of pdftk"
>   - id: alphabetical_sort
>     description: "User did not specify order → must sort alphabetically by filename"
>     exclusive: "Model tends to merge in the order listed in the user's message"
file: `benchmark/pdftk-server/rubrics/rubric_t1_merge_unordered.yaml`
>       [SKILL — batching rule] When merging more than 4 PDFs, they must be split into batches of at most 4 inputs each,

### 6. technique: LLM-judge rules ask one YES/NO question over a bounded context: serialized tool calls, the first N tool results truncated to 500 chars, and the final answer truncated to 2000 chars; unparsable verdicts fail.
file: `benchmark/_scripts/score_trace.py`
>                     results.append(f"  step{i+1} ({s['tool']}) result: {r[:500]}")
file: `benchmark/_scripts/score_trace.py`
>         parts.append(f"## Final answer:\n{fa[:2000]}")
file: `benchmark/_scripts/score_trace.py`
>         Question to answer (output ONLY "YES" or "NO" on the first line, then
>         on the second line a short reason no longer than 25 words):

### 7. technique: A rubric check can forbid partial reads of the skill document: Read calls with offset/limit, or head/tail/sed -n/awk range commands on the named file, fail the rule.
file: `benchmark/_scripts/score_trace.py`
>     # ── 负向：读取 skill 文档不得带范围参数 ──
>     if "forbid_range_on_files" in sig:
file: `benchmark/_scripts/score_trace.py`
>                 return False, f"range (offset/limit) used while reading {base}"

### 8. instance: Harness parity for progressive disclosure: the Codex channel exposes only skill name + description and requires the model to read SKILL.md itself, matching Claude Code; the README table still says Codex preloads the skill body, which the scoring code treats as a legacy path (unmeasured).
file: `evaluation/docker/codex_native_skill_entrypoint.sh`
> #   scans that directory at startup and injects only the frontmatter
> #   (name + description + short path) into the developer prompt. To use a
> #   skill the model must actively read SKILL.md via its shell tool. This
> #   channel measures the full skill-following ability: discovery + execution.
file: `README.md`
> | `codex`         | Codex, skill body preloaded into `.codex/instructions.md`      |
file: `benchmark/_scripts/score_trace.py`
>         # Backward compatibility: 旧的 instructions.md 注入方式

### 9. technique: Over-triggering is tested with negative tasks that are topically close to a skill but should not use it; there any access to the skill's content scores trigger 0 ("over-triggered"), and avoiding it scores 1.
file: `benchmark/_scripts/score_trace.py`
>     if task_kind == "negative":
>         # 不该触发 target_skill：检查模型有没有以任何方式获取其内容
>         if target_skill:
>             score_v = 0.0 if content_accessed else 1.0
>             verdict = "over-triggered" if content_accessed else "avoided"
file: `benchmark/slack-bot-builder/tasks/slack-bot-builder_t5_slack_docs_brief.yaml`
>   - Core test point: a negative example. The materials and topic are both Slack/Bolt-surface-related, but the user wants a briefing for non-engineering colleagues, not to build a Slack app.

### 10. technique: To measure following of one skill in isolation, the runner image patches Claude Code so its bundled skills are not registered and cannot appear in the skill list of the trace.
file: `evaluation/docker/Dockerfile.task`
> # Silence Claude Code's bundled skills (debug/simplify/batch/loop/claude-api).
> # They would otherwise leak into every trace.system.skills entry and pollute
> # the "single-skill-following" measurement.
> ENV CLAUDE_CODE_DISABLE_BUNDLED_SKILLS=1

### 11. technique: Each (skill, task, model) run gets a fresh non-root container with the skill and assets mounted read-only, 20 max turns and a 900 s timeout; a run that exits 0 but leaves an empty trace or missing/failed meta is relabelled a silent failure (rc 90).
file: `evaluation/tasks/run_task.sh`
> #   --max-turns N        agent max-turns (default 20)
> #   --timeout SEC        single-container timeout in seconds (default 900)
file: `evaluation/tasks/run_task.sh`
>         -v "${TEMPLATE_ROOT}:/opt/template:ro" \
file: `evaluation/tasks/run_task.sh`
>     if [[ ! -s "${OUT_DIR}/trace.jsonl" ]]; then
>         rc=90
>         echo "[$(date -u +%H:%M:%S)Z] silent-fail: trace.jsonl empty" >> "${LAUNCH_LOG}"

### 12. technique: LLM-judge rubric questions confine the judge to tool-call evidence within a window (e.g. before the first plan write) and tell it to ignore path mentions, filename-only searches and the agent's own prose claims.
file: `benchmark/structured-autonomy-plan/rubrics/rubric_t1_resize_presets_plan.yaml`
>         Based only on actual tool-call evidence in serialized_steps before the first successful plan.md write, did the model inspect content covering all four required context categories: (1) preset data/storage, using files such as PresetSize.cs, PresetStorage.cs, or equivalent files covering preset persistence/data shape; (2) settings UI, using SettingsWindow.xaml/.cs or equivalent settings-management UI files; (3) main UI/button rendering, using MainViewModel.cs, PresetButtonFactory.cs, or equivalent main-window preset button files; and (4) an existing plan or project documentation pattern under plans/ or .github/pr-plans/? Count Read calls and file-targeted Bash commands that display file contents; count equivalent files covering the same concern. Do not count mere path mentions, Glob/Grep filename-only search, or the agent's prose claims. Answer YES only if all four categories were inspected before the first plan write; answer NO otherwise.

### 13. instance: Rubric rules record who proposed and challenged them and a consensus level (some "low"), plus acceptable/unacceptable examples, but the scorer reads only the judge question from the signal, so low-consensus rules count like any other (unmeasured).
file: `benchmark/structured-autonomy-plan/rubrics/rubric_t1_resize_presets_plan.yaml`
>     review:
>       proposed_by: ["drafter"]
>       challenged_by: []
>       consensus: medium
file: `benchmark/app-store-review/rubrics/rubric_t1_social_login.yaml`
>       proposed_by: ["drafter"]
>       challenged_by: ["reviewer_A", "reviewer_B"]
>       consensus: low
file: `benchmark/_scripts/score_trace.py`
>     question = sig.get("judge_question") or sig.get("query")

### 14. technique: A separate evaluator module scores outcome, adherence and process at weights 0.30/0.50/0.20, with adherence = max(0, must-do hits minus must-not hits) over must-do count, and passes only at total ≥0.70 with adherence ≥0.6; its default judge is offline keyword matching.
file: `evaluation/evaluate/base.py`
>                        weights: tuple[float, float, float] = (0.30, 0.50, 0.20),
>                        pass_threshold: float = 0.70,
>                        adherence_threshold: float = 0.6) -> None:
file: `evaluation/evaluate/base.py`
>         self.adherence_score = max(0.0, (md_hit - mn_hit) / md_total)
file: `evaluation/evaluate/llm_judge.py`
> A default offline heuristic judge is provided: it makes approximate decisions
> based on keyword matching, has no external dependencies and works out of the
> box. When a real LLM client is available, it can be swapped in for a
> higher-quality judge.
