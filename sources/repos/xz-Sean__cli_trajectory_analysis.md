---
repo: xz-Sean__cli_trajectory_analysis
url: https://github.com/xz-Sean/cli_trajectory_analysis.git
commit: 22c1d011735d2e6fb4ca7370845eed804bfbc8ec
studied: 2026-11-16
files_read: [README.md, results/findings_RQ123.md, docs/oracle_VARIANTS.md, validation/README.md, scripts/build_oracle_batch.py, results/results_rq1.json, results/results_rq4_gate.json, results/variance_decomp.csv]
---
Replication package for "Failure as a Process: An Anatomy of CLI Coding Agent Trajectories": 1,794 human-annotated Terminal-Bench trajectories (89 tasks, several models across OpenHands, MiniSWE and Terminus2 scaffolds) with three failure timestamps (error, lock-in, first observable), a root-cause taxonomy, a prefix-based LLM failure monitor experiment, and an environment-replay validation of the annotations. Most analysis notes are in Chinese.

## Items

### 1. finding: Verification discipline separates passing from failing runs: 96.1% of passing runs verify before claiming done vs 24.4% of failing runs before lock-in; in 57 of 59 mixed tasks passes verified more, 0 the reverse.
file: `results/findings_RQ123.md`
> - pass 宣称前验证 **96.1%** [94.4–97.5] vs fail 锁死前验证 **24.4%** [22.0–26.9];
> - 任务内配对零反例:59 个混合任务中 **57 个 pass 验证率更高、0 个相反**,sign p≈1.4×10⁻¹⁷;
limits: one annotator per trajectory (no inter-annotator agreement); bootstrap CIs; the shipped results_rq1.json was generated with n_boot 50; the exploration difference is not significant within tasks (paired 27/59, p=0.6).

### 2. finding: Most failures are epistemic, not capability limits: 57.9% start from epistemic triggers (false premise 30.7%, spec neglect 14.9%) vs 32.8% capability and knowledge gaps; holds at 56.3% after excluding all-fail tasks.
file: `results/findings_RQ123.md`
> **F1 ★ 失败主要是认知性的,不是能力性的。** 认知性触发占 **57.9%** [CI 0.55–0.61]:false_premise **30.7%** 居首、spec_neglect **14.9%**、misread_output 4.4%、ignored_signal 4.1%、premature_action 3.7%;能力性触发 **32.8%**(knowledge_gap 24.0% + capability_limit 8.8%);环境 9.4%。
file: `results/findings_RQ123.md`
> 认知主导 **56.3%**(vs 全集 57.9%)
limits: 1,184 failed trajectories, single annotator each; knowledge_gap counted on the competence side by the authors' choice (counting it as epistemic would raise the share to 82%); categorical labels are not covered by the replay validation.

### 3. finding: Failure is two-phase: the decisive error (median step 7) precedes lock-in (median step 12); 60.9% of failures have a window of at least one step and 43.9% at least three, which agents almost never use.
file: `results/findings_RQ123.md`
> 犯错(t_err 中位 7)与锁死(t_commit 中位 12)是两个可区分时刻;60.9% 的轨迹有 ≥1 步的犯错—锁死窗口、43.9% 有 ≥3 步,但 agent 几乎从不利用。
file: `validation/README.md`
> | reference solution passes at every snapshot, t_err-1 .. t_lock+5 | 367 / 434 (84.6%) |
limits: human-annotated timestamps; the environment replay of 434 failed trajectories (MiniSWE and Terminus2 only) found the reference solution still passing at every snapshot through t_lock+5 in 84.6%, so annotated lock-in is mostly behavioural, not an objectively unrecoverable state; t_err contradicted in 21/434, t_lock in 5/434.

### 4. finding: A prefix-only failure monitor's recall rose from 18.2% to 28.8% (F1 29.8% to 41.1%) when given the task's core requirements, while rewording its judgment criteria alone added 3.8 points; precision fell from 82.0% to 71.9%.
file: `docs/oracle_VARIANTS.md`
> | **V1** | conservative | slug | 14.4% | 88.3% | 24.7% |
> | **V2** | **calibrated** | slug | 18.2% | 82.0% | 29.8% |
> | **V3** | calibrated | **spec** | **28.8%** | 71.9% | **41.1%** |
file: `docs/oracle_VARIANTS.md`
> - **V1 → V2**：固定 slug，只把判断标准保守→校准 → "校准措辞值多少" = +3.8pp recall。
file: `docs/oracle_VARIANTS.md`
> - 600 条轨迹：300 失败 + 300 成功；来自 89 个 Terminal-Bench 任务、21 个 agent×model 单元(21/21 全覆盖)。
limits: monitor is Sonnet 4.6 at temperature 0, one call per prefix (2659 prefixes from 600 trajectories); no repeats; unparseable outputs counted as no alarm (V3: 59).

### 5. finding: Giving the monitor the spec helped only spec-relative failures: spec-neglect recall went 3% to 22% and silent-failure recall 14.2% to 28.4%, while self-revealing environment errors barely moved (38% to 42%).
file: `docs/oracle_VARIANTS.md`
> | spec_neglect（漏需求） | 3% | **22%** | 规格相对，7× |
file: `docs/oracle_VARIANTS.md`
> | environment_obstacle（环境报错） | 38% | 42% | **自暴露，几乎不变** |
file: `docs/oracle_VARIANTS.md`
> | recall: silent | 13.5% | 14.2% | **28.4%** |
limits: same setup as the V2 vs V3 ablation (Sonnet 4.6, temp 0, single run); spec injected without difficulty labels; per-trigger counts not stated in the table.

### 6. finding: Real-time monitoring confirms failure rather than forewarning it: only 3.7%-8.7% of failures were caught before lock-in, with median lead time 0 steps, although annotators saw precursors in hindsight in 68%.
file: `results/findings_RQ123.md`
> - 但实时监视器只看前缀时,**lead_median = 0、lead_mean 仅 0.7–1.9 步**,几乎只在锁死当步或之后才报警(caught_before_commit 仅 3.7%–8.7%);
file: `results/findings_RQ123.md`
> - 标注者事后看全程,68% 的失败在锁死前有可观察先兆(tierA,**中位提前 6 步**);
limits: three prompt variants on the same 600 trajectories, Sonnet 4.6; hindsight precursors are single-annotator labels.

### 7. technique: Failure-monitor prompt reverses the burden of proof: a decisive error in place with no on-point correction counts as committed, busy-looking activity is not recovery, and output is JSON with confidence, decisive_step and a 25-word verbatim evidence quote.
file: `scripts/build_oracle_batch.py`
> - A decisive error IS committed-to-failure once it is in place AND the agent is not, in the \
> shown steps, actively and correctly fixing THAT error. Continued activity that does not \
> target the decisive error — more commands, new sub-tasks, cosmetic edits, re-running the \
> same broken thing — is NOT recovery.
file: `scripts/build_oracle_batch.py`
> "evidence": "<≤25-word verbatim quote from the prefix>",

### 8. idea: Evaluate a failure monitor on prefixes whose label depends on the moment of lock-in, not task difficulty: early cuts of a failing run count as not-yet, and early-prefix false positives on successful runs test for difficulty leakage.
file: `docs/oracle_VARIANTS.md`
> 这样监视器无法靠"任务一看就难"蒙混——同一条失败录像，早切的正确答案是"没事"，晚切才是"搞砸了"。
file: `docs/oracle_VARIANTS.md`
> - **§4 泄漏检查** = 成功轨迹各深度前缀的误报率（靠难度作弊的话，早期前缀就该乱喊）。

### 9. finding: On long trajectory prefixes the LLM monitor sometimes stopped judging and continued role-playing the agent's trajectory; 59 V3 outputs were unparseable this way.
file: `docs/oracle_VARIANTS.md`
> **(b) 长轨迹"续写"现象（真实失败模式）**：对很长的代码轨迹前缀，监视器有时**不跳出来当裁判，反而"入戏"继续扮演 agent 往下写轨迹**(`Let me look at... [Step 14] $ sed -n...`)，完全不给判断。剩余无法解析的就是这类，按"未喊停"计入(保守)。各版残留：V1=18(含8 POSITIVE)、V2=8(含1)、V3=59(含2)。
limits: Sonnet 4.6; the authors suggest an assistant prefill of {"committed": would remove it but did not test this.

### 10. finding: After lock-in, failing agents shift from exploring to verifying and claiming: exploration share 43.1% to 7.7%, verification 4.5% to 29.9%, completion claims 0.1% to 16.9%, so verification comes after the irreversible point.
file: `results/findings_RQ123.md`
> - 探索 E 43.1%→7.7%(仅 6.3% 的轨迹锁死后探索上升);
> - 验证 V 4.5%→29.9%(72.6% 上升);
> - 宣称 C 0.1%→16.9%(71.6% 上升);
limits: per-trajectory paired comparison on annotated action segments; single annotator.

### 11. finding: Stopping at the monitor's first alarm would save 27%-39% of failing-run steps at a cost of 1.4%-5.5% of successful-run steps (net 25%-34%); the better-recall V3 monitor saved barely more than V2.
file: `results/findings_RQ123.md`
> 在首次报警处停手,save 27%–39%、cost 1.4%–5.5%、net 25%–34%。
file: `docs/oracle_VARIANTS.md`
> | early-stop net (save / cost) | 25.2% (27%/1.4%) | 33.2% (36%/3.1%) | 33.8% (39%/5.5%) |
limits: counterfactual computed from logs, counting only savings from alarms at or after lock-in; same monitor setup as above.

### 12. finding: Whether a run passes depends most on the model x scaffold pairing (interaction 40% of variance), but how failing runs fail is driven by the model: failure tail length 44% model vs 8% scaffold.
file: `results/findings_RQ123.md`
> 成功率方差分解:model 31% [0.14–0.55] 与 agent 29% [0.04–0.50] 大幅重叠不可区分,**交互项 40% [0.22–0.69] 为最大成分**。
file: `results/findings_RQ123.md`
> 失败尾长 model 44% [0.18–0.53] vs agent 8% [0.02–0.21]——CI 干净分离
limits: 21 agent x model cells; bootstrap CIs are wide; the authors say step-cap confounding was ruled out (near-cap 0.2-0.3%).

### 13. finding: Fabrication appears in 25.7% of failures and 83.9% of it starts at or after lock-in (an exit strategy, not a cause); the same behaviour shows up in 6.4% of passing runs.
file: `results/findings_RQ123.md`
> fabrication 占失败 25.7%,其中 83.9% 起始于锁死当步或之后——是 coping 而非 root cause。同种行为也出现在 6.4% [4.4–8.4] 的成功里(suspicious_pass:proxy 解、硬编码输出)
limits: human labels; the rule-based fabrication check exists but its agreement number is not in the files read.

### 14. finding: Successful recoveries finish in a median of 5 steps with 91% within 20 steps; failed recovery attempts drag a median of 13 steps (p90 62), so attempts past about 20 steps rarely succeed.
file: `results/findings_RQ123.md`
> 成功的恢复中位 5 步完成、91% 在 20 步内;失败的恢复尝试中位拖 13 步、p90 达 62 步、最多 122 次尝试。
limits: none stated beyond single-annotator labels.

### 15. finding: Terminal-Bench difficulty is each task author's label, with no rubric; on 89 tasks, failed/passed trajectories were 150/309 easy, 517/225 medium and 517/76 hard, and a stale table disagreed on 107 of 241 labels
file: `validation/corpus_filtering/metadata_reconciliation.md`
> # E7 metadata reconciliation (89 paper tasks)
file: `validation/corpus_filtering/metadata_reconciliation.md`
> Split by outcome (FAIL = record has `t_err`):
>
> | source | easy F/P | medium F/P | hard F/P |
> |---|---|---|---|
> | pinned_task_yaml | 150/309 | 517/225 | 517/76 |
> | merged_tasks.json | 150/309 | 517/225 | 517/76 |
> | task_stats.md | 322/262 | 558/309 | 304/39 |
>
> How difficulty is determined: it is the `difficulty` field that each task author wrote in `task.yaml` (values easy/medium/hard; no rubric is enforced by the benchmark). The paper's trajectory-level counts simply attach each task's label to every one of its analysed trajectories.
>
> ## Sanity check on `terminal_bench_task_stats.md` (all tasks)
>
> Its per-task table has 241 rows, 241 in common with the pinned checkout; it disagrees with the pinned task.yaml on category for 118 and on difficulty for 107 of them. The header tables of that file (difficulty 64 easy / 120 medium / 57 hard; category counts) equal the pinned checkout's marginals ({'hard': 57, 'easy': 64, 'medium': 120}), but the marginals of its own per-task table are {'hard': 49, 'easy': 71, 'medium': 121}, i.e. the per-task table is inconsistent with the file's own header. The per-task rows therefore do not reflect any version of the benchmark's task.yaml files and must not be used as a metadata source; the pinned task.yaml is authoritative.
limits: Counts are trajectories (failed/passed), not tasks; pooled over the agents in a trajectory corpus on 89 retained tasks; retention itself depended on difficulty (chi2 p=0.017); no rubric or rater identity behind the labels.
decision: evaluation/9 (supports): Author labels track failure here, but they are unrubricked choices and an outdated copy changed many of them. That supports recording which labels, and whose, set the scale.
