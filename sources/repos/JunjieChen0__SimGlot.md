---
repo: JunjieChen0__SimGlot
url: https://github.com/JunjieChen0/SimGlot
commit: 3c09ed0c1b4d81460936e93d9df73a869a6ee6d4
studied: 2026-11-16
files_read: [README.md, docs/limitations.md, artifact/oracle_audit/README.md, artifact/oracle_audit/detectors.py, vendor/tau-bench/tau_bench/envs/base.py, artifact/analysis/scripts/db_replay.py, artifact/analysis/scripts/degeneration_modes.py, results/summary/b_analysis.txt, results/summary/e1_full_analysis.txt, results/summary/e3_blind_adjudication.txt]
---
Research artifact for an empirical study that audits an agent benchmark's evaluation harness (tau-bench retail and airline) as software: an oracle defect that inflated pass rates, a fault-injection-validated oracle-integrity test suite, and a study of how the language of the agent's documents changes trajectory degeneration.

## Items

### 1. finding: A reward function that reset the env DB to compute a ground-truth hash and never restored it inflated labels for a harness scoring after session end: 4,194 vs 2,883 replayed DB passes over 4,320 episodes; success 94.3% to 65.5%.
file: `README.md`
>    environment database to build a ground-truth hash and never restores it. The value it *returns*
>    is correct, and the benchmark's own runner is unaffected — it becomes a wrong label only for a
>    harness that scores an episode *after* the session ends and therefore re-reads an environment
>    holding the reference solution. Our harness did exactly that. Across 4,320 episodes the archived
>    labels report **4,194** database passes where an independent replay of the recorded tool calls
>    gives **2,883**; measured success falls from **94.3 % to 65.5 %**.
file: `README.md`
> | v2 (current) | 21 October 2026 | expanded related work; clarified methodological and statistical limitations; added replay-corrected agent comparisons — the per-agent effect of the scoring correction (24–34 points) and the resulting change in which agent ranks strongest |
limits: one benchmark (tau-bench retail and airline share one scoring implementation); the defect only mislabels harnesses that re-read env state after the session; all models from one provider with no deterministic seed.

### 2. technique: Oracle fix: snapshot data, actions and user before replaying the reference solution to compute the ground-truth hash, and restore them in a finally block so scoring cannot leave the environment in the reference state.
file: `vendor/tau-bench/tau_bench/envs/base.py`
>         _data_snapshot = self.data
>         _actions_snapshot = list(self.actions)
>         _user_snapshot = getattr(self, "user", None)
>         try:
>             self.data = self.data_load_func()
>             for action in self.task.actions:
>                 if action.name not in self.terminate_tools:
>                     self.step(action)
>             gt_data_hash = self.get_data_hash()
>         finally:
>             self.data = _data_snapshot
>             self.actions = _actions_snapshot

### 3. technique: Re-score episodes by deterministically replaying recorded tool calls on clean data and hashing the final DB, cached by trace content; replay fidelity checked by matching 33,402 archived tool observations byte for byte.
file: `artifact/analysis/scripts/db_replay.py`
> 只读地、确定性地重放：干净数据 + 按序施加 `agent_trace` 里的工具调用 → 智能体真实终态哈希；
> 与「干净数据 + 参考动作」的哈希比较，得到**修正后的** DB 判定。
file: `artifact/analysis/scripts/db_replay.py`
> 保真度自检：主矩阵 33,402 个工具步的观察串与归档**逐字一致**（0 处不符），

### 4. technique: Oracle-integrity suite of 8 checks in two families: state invariants (scoring must not mutate state, repeat-consistent, order-independent, exception-safe, terminal-step stable) and known-answer controls (negative, positive, format-tolerance).
file: `artifact/oracle_audit/README.md`
> | | **INV-5** | 结束步状态稳定 | 会话结束步**不得改变数据库状态**、不得留下多余动作 |
> | 对照 | **CTL-1** | 负对照 | ①什么都没做 ②说了该说的输出但没写数据库 —— **都必须判不通过** |
file: `artifact/oracle_audit/detectors.py`
> DETECTOR_ORDER = ["INV-1", "INV-2", "INV-3", "INV-4", "INV-5", "CTL-1", "CTL-2", "CTL-3"]

### 5. finding: Over 21 injected oracle-defect variants x 3 targets, the full suite detected 54 of 57 resolved variants; 4 of 8 checks are load-bearing, and the greedy subset INV-4, CTL-1, INV-3, CTL-3 covers 54/54.
file: `README.md`
>    fault-injection battery of seven defect classes. Over 21 variants × 3 targets the full suite
>    detects **54 of 57** on the primary denominator, misses exactly one combination on all three
>    targets, and four of the eight checks are load-bearing while four are redundant.
file: `results/summary/b_analysis.txt`
>   ⇒ 最小可用子集（贪心）：['INV-4', 'CTL-1', 'INV-3', 'CTL-3']
>      覆盖 54/54 个**主分母中已检出**的变体；全部 8 项为 8 项，去掉 4 项不改覆盖。
limits: the defect battery is author-constructed, so detection is conditional on this battery, not a rate for unknown defects; misses an oracle that swallows its own exception; conservative denominator (with 6 unresolved variants) is 56/63; greedy subset is sufficient, not claimed minimal; AppWorld portability attempt failed and reports no rate.

### 6. idea: State invariants and known-answer controls are not substitutes when testing an eval oracle: a saturated or DB-blind oracle passes every invariant, while state pollution and order dependence are caught only by invariants.
file: `artifact/oracle_audit/README.md`
> **两族不可互相替代**：C5/C6（饱和、忽略数据库）只有对照抓得到；C1/C4（状态污染、顺序依赖）
> 只有不变量抓得到。§4 的矩阵证明这一点。

### 7. finding: Translating parts of the agent's environment to Chinese cut trajectory collapse (>=5 consecutive replies of <=2 tokens with no tool call) from 9.81% (English) to 0.65% (tool descriptions only) and 1.76% (all), on 1080 cells each.
file: `results/summary/e1_full_analysis.txt`
>   en             9.81% (106/1080)   1080   全英文基线（v1.0 主矩阵）
>   zh_p           2.59% ( 28/1080)   1080   仅政策 wiki 中文
>   zh_t           0.65% (  7/1080)   1080   仅工具说明中文
>   zh_e           4.54% ( 49/1080)   1080   仅错误串中文
>   zh             1.76% ( 19/1080)   1080   全中文（v1.0 的 2×2 臂）
file: `docs/limitations.md`
>   maximal run of at least five consecutive reply steps each spending at most two completion tokens
file: `artifact/analysis/scripts/degeneration_modes.py`
> RUN_NEED, TOK_MAX = 5, 2
limits: retail, 30 tasks x 6 simulators x 2 user languages x 3 repeats; arms from different run periods and the provider exposes no immutable model version; component ordering has 17% power and is called an observation; collapse is an operational definition on token counts; README says aggregate success is unchanged, but e1_full_analysis.txt reports success deltas of +5.09 to +9.63 pp with CIs not crossing zero (secondary output).

### 8. finding: A blind LLM adjudicator agreed with the mechanical collapse criterion on 206/210 items (0.981, Cohen's kappa 0.962), 2 of 212 dropped as unparseable.
file: `results/summary/e3_blind_adjudication.txt`
> 条目 212 ｜ 成功 210 ｜ 解析失败 2
file: `results/summary/e3_blind_adjudication.txt`
> 整体一致率 0.981（206/210，Wilson 95% [0.952, 0.993]）｜ Cohen's κ 0.962
file: `docs/limitations.md`
> - **The independent adjudication is a language model, not a person.** The reported 98.1 % is
limits: agreement with the mechanical criterion, not accuracy against a human reference; sample is archive positives plus matched negatives, not a deployment distribution.

### 9. finding: On tau-bench airline with gpt-4o, native tool-calling beat text-action strategies: Pass^1 0.420 (TC) vs 0.365 (Act) vs 0.325 (ReAct), though ReAct overtook Act from Pass^2 (0.233 vs 0.217)
file: `vendor/tau-bench/README.md`
> | [TC (gpt-4o)](https://platform.openai.com/docs/guides/function-calling)     | 0.420     | 0.273     | 0.220     | 0.200     |
file: `vendor/tau-bench/README.md`
> | [Act](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.365 | 0.217 | 0.160 | 0.140     |
> | [ReAct](https://arxiv.org/abs/2210.03629) (gpt-4o)     | 0.325 | 0.233 | 0.185 | 0.160     |
limits: airline domain only (Act and ReAct are "??" for retail); one agent model (gpt-4o) with a gpt-4o user simulator by default; vendored copy whose README warns the airline and retail tasks are outdated and superseded by τ³-bench; trial counts not stated in the README.

### 10. finding: Agent reliability decays across repeated trials on tau-bench: the best airline agent (claude-3-5-sonnet-20241022) falls from Pass^1 0.460 to Pass^4 0.225, and in retail from 0.692 to 0.462
file: `vendor/tau-bench/README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.460**     | **0.326**     | **0.263**     | **0.225**     |
file: `vendor/tau-bench/README.md`
> | [TC (claude-3-5-sonnet-20241022)](https://www.anthropic.com/news/3-5-models-and-computer-use)      | **0.692**     | **0.576**     | **0.509**     | **0.462**     |
file: `vendor/tau-bench/README.md`
> **⚠️ WARNING: The tasks in this repo are not updated.** This repository contains outdated versions of the airline and retail tasks. Please use [τ³-bench](https://github.com/sierra-research/tau2-bench) for the latest fixed tasks and new domains.
limits: leaderboard of 2024 models on outdated (since fixed) airline and retail tasks; tool-calling strategy; LLM user simulator; the README does not define Pass^k or state trial counts; vendored upstream data, not measured by SimGlot.
