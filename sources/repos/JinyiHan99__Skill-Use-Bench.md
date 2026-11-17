---
repo: JinyiHan99__Skill-Use-Bench
url: https://github.com/JinyiHan99/Skill-Use-Bench
commit: 1a80e93479e1a9f5ce4be2e27550edaf7f9d6ffc
studied: 2026-11-16
files_read: [README.md, benchmark/README.md, benchmark/_scripts/score_trace.py, benchmark/_scripts/score_matrix.py, evaluation/tasks/_build_prompt_from_task.py, evaluation/docker/agent_entrypoint.sh, evaluation/docker/codex_native_skill_entrypoint.sh, benchmark/pdftk-server/tasks/t1_merge_unordered.yaml, benchmark/pdftk-server/rubrics/rubric_t1_merge_unordered.yaml, benchmark/pdftk-server/skill/skill.md, benchmark/pdftk-server/skill/skill.original.md]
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
