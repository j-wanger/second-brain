---
repo: HuangShengZeBlueSky__dsh-harness-evolution
url: https://github.com/HuangShengZeBlueSky/dsh-harness-evolution
commit: 0adcc26e7e5259ab1ca13a0a21650126969d5bd2
studied: 2026-11-16
files_read: [README.md, LEADERBOARD.md, docs/METHOD.md, docs/METHODS.md, docs/SCALING-METHOD.md, docs/ARCHITECTURE-PILOT.md, results/research/README.md, evolution/prompts/L4-L5.md, evolution/src/dsh_evolve/loops/loop_policy.py, evolution/src/dsh_evolve/loops/l45.py, evolution/src/dsh_evolve/loops/learning.py, docs/METRICS.md, docs/CURVES.md, docs/PUBLISHING.md, docs/RUNNING.md, docs/REPRODUCING.md, docs/ARCHITECTURE-LAB.zh-CN.md, evolution/prompts/INNER_PROMPT.txt, evolution/prompts/OUTER_PROMPT.txt, evolution/prompts/L1-L3.md, evolution/prompts/L6.md, evolution/prompts/PLAYBOOK.md, evolution/src/dsh_evolve/loops/l123.py, evolution/src/dsh_evolve/loops/l6.py, evolution/src/dsh_evolve/loops/l789.py, evolution/src/dsh_evolve/keeper.py, evolution/extensions/feedback/scope.py, evolution/extensions/feedback/prediction_outcomes.py, evolution/extensions/feedback/online_feedback.py, evolution/extensions/feedback/semantic_worker.py, results/research/highpoint_policy.py, evolution/reference/simple-fixed40/simple_loop.py, harnesses/osbench/20261030-l4-h0-sol61-v03/README.md, harnesses/osbench/20261030-l4-h0-sol61-v03/plugins/inspection-contract.mjs]
deepened: 2026-11-16
---
A research release on evolving the runtime harness (plugins for state, action checks, receipt handling, recovery) around a frozen Qwen3-4B actor, where an outer coding-agent optimizer reads training traces, edits plugins, and a program adopts or rejects each candidate; it publishes artifacts, curves, token accounting and an unusually candid audit of what the results do and do not show.

## Items

### 1. finding: Evolving only the harness around a frozen Qwen3-4B raised success from the bare model's 16.51 to 95.41 on ALFWorld and 44.00 to 70.56 on DBBench, but only to 84.17 on Telecom where Life-Harness v3 reports 90.00.
file: `LEADERBOARD.md`
> | Bare | Qwen3-4B | P-L | — | 16.51 | 44.00 | 29.50 | 21.50 | 25.83 |
file: `LEADERBOARD.md`
> | Our framework | Qwen3-4B | H | 8–40 | 95.41 ± 0.00 / 27.86M | 70.56 ± 0.38 / 127.07M | 47.00 ± 0.87 / 116.97M | 39.35 ± 2.12 / 26.02M | 84.17 ± 10.10 |
file: `README.md`
> | Telecom | [84.17% · v06](harnesses/telecom/20261026-start-luna-repaired-v06) | — | 90.00% |
file: `README.md`
> These artifacts come from different methods and protocols, not one unified algorithm. Each final artifact follows its campaign selection rule; cross-campaign ranking and retrospective peaks use observed tests. Paper budgets, repeats, and Telecom simulator/access differ. The full leaderboard retains ALIGN, AgentSquare, Meta-Harness, AHE, and historical Life-Harness versions.
limits: artifacts come from different methods and protocols; the bare row is a Life-Harness paper adaptation, not a local run; the WebShop/OSBench figures in the "our framework" row are retrospective peaks, not the campaign's own final selection; SD is over test repeats of one selected checkpoint, not over independent searches; Telecom simulator/access differs.

### 2. finding: An executable plugin intervention (state, action check, bounded recovery) measured 95/120 with it vs 80/120 without on Telecom V4, with 15 improvements and no regressions in the paired test.
file: `docs/METHODS.md`
> 1. **The useful DSH capability is executable intervention, beyond additional prompting.** State, action checks and bounded recovery expose inspectable intervention points. One Telecom V4 paired test measured 95/120 with the intervention versus 80/120 without it: 15 improvements and no regressions. This supports that plugin under that protocol, not all plugins or the whole search method.
limits: one paired test of one plugin under one protocol; "not all plugins or the whole search method".

### 3. finding: Accepted harness edits often help for reasons other than the planned repair: eleven of 40 L6 acceptances repaired none of their planned targets while gaining on other tasks, plus four more among 75 acceptances across L7-L9.
file: `docs/METHODS.md`
> 4. **Total gains and explanation accuracy are separate metrics.** Eleven of 40 L6 acceptances repaired none of their planned targets while gaining on other tasks. Such gains may remain useful without supporting the original explanation. The current native records contain another four zero-target-repair acceptances among 75 acceptances across L7–L9, including both L8 variants.
limits: none stated beyond counts from native records; single campaigns per method.

### 4. finding: Checkpoint selection on development data left headroom: OS L4's final selection tested 38.89% while an earlier accepted v03 tested 39.35%; the continued Web method selected 44.33% while retrospective v12 scored 47.00%.
file: `docs/METHODS.md`
> 3. **Generation and checkpoint selection both need improvement.** OS L4’s final selection tested at 38.89%, while accepted v03 later tested at 39.35%. The continued Web method selected 44.33%, while retrospective v12 scored 47.00%. This shows selection mismatch; it does not justify selecting final models on test results.
limits: retrospective tests of other checkpoints; authors state it "does not justify selecting final models on test results".

### 5. finding: Higher mean success did not mean higher reliability: on OSBench, mechanism feedback beat summary feedback on mean strict success (32.87% vs 29.40%) but had fewer tasks passing all three trials (25.00% vs 26.39%).
file: `docs/METHODS.md`
> | Summary |127/432 (29.40%)|47/144 (32.64%)|38/144 (26.39%)|
> | Mechanism |142/432 (32.87%)|58/144 (40.28%)|36/144 (25.00%)|
file: `docs/METHODS.md`
> The any/all values are empirical proportions from these three tests, with one search per arm. Source: [native per-run statistics](../results/research/runs.json), run IDs `failure-frontier-fivebench-20261029/experiments/osbench/dsh-summary` and `failure-frontier-fivebench-20261029/experiments/osbench/dsh-mechanism`.
limits: one adaptive search per arm; three test trials of the selected artifact are not three independent searches; mechanism feedback trailed summary on ALFWorld (94.50% vs 95.41%) and raised no benchmark past the previous best.

### 6. idea: More complex optimizer loops are not automatically better; added machinery (cross-round experience, component assembly) must earn its place against simpler loops under matched resources.
file: `docs/METHODS.md`
> 2. **More complex loops are not automatically better.** L4/L5 are strong in the three-benchmark campaigns. L9 leads L7–L9 but does not consistently beat earlier methods. L8 delivered experience across rounds without consistent test gains.

### 7. idea: A method label does not define an experiment: successive "levels" also changed train/validation splits (300 vs 240+60), so publish task identities and partitions with each method and do not read successive labels as one-feature ablations.
file: `docs/METHODS.md`
> **New code-audit finding: the method name does not define the experiment.** L4 H0 DB/Web use 300 training tasks with no independent validation; corresponding L1-L3/L5 instances use 240 training plus 60 validation; L6 uses 300 training without validation; L7-L9 use 300+60. Publish task identities and partitions alongside method names, rather than presenting successive labels as one-feature ablations.

### 8. technique: Program-owned adoption gate for optimizer-proposed harness edits: adopt only if the edited plugins were observed actually changing runtime behavior, training score rose and validation did not fall; test is allowed only on the sealed final checkpoint.
file: `evolution/src/dsh_evolve/loops/l45.py`
>   r=super().report(name,parent);parent=r['parent'];mode=self.cfg['loop']['variant'];domain=self.cfg['domain'];observed=bool(r['observed_changed_plugins']);train_gain=r['after']['mean']-r['before']['mean'];eligible=observed and train_gain>0;va=vb=None
file: `evolution/src/dsh_evolve/loops/l45.py`
>    if split!='test' or seal.get('candidate')!=name:raise ValueError('Only the final selected checkpoint may be tested after all configured decisions')
file: `evolution/src/dsh_evolve/loops/loop_policy.py`
>  write(root/'selection.json',{'candidate':best,'validation':champion_val,'selection':'validation; never test'})

### 9. technique: Before each edit the optimizer must maintain a map of the current agent: the loop writes AGENT_STATE.md listing enabled plugins and the hooks found in their source, and refuses to evaluate a candidate without a written proposal.md.
file: `evolution/src/dsh_evolve/loops/l45.py`
>    if not (p/'proposal.md').exists() or not (p/'proposal.md').read_text().strip():raise ValueError('Maintain agent-state.md and write a concise proposal.md before evaluation')
file: `evolution/prompts/L4-L5.md`
> 每轮prepare会生成AGENT_STATE.md和候选agent-state.md，登记当前父版和启用模块。先阅读并补充每个插件解决的问题、实际能力、状态与钩子关系、已知失败和能力重叠。随后写候选proposal.md，再改代码。不要让自动提取的钩子列表代替对能力的理解。

### 10. technique: Cross-campaign "experience" is distilled by a separate read-only sandboxed agent call fed only training-side decisions and paired changes, explicitly barred from test files, so learned guidance cannot leak held-out data.
file: `evolution/src/dsh_evolve/loops/learning.py`
>     command=list(learning['command'])+['exec','--sandbox','read-only','-c','approval_policy="never"',
file: `evolution/src/dsh_evolve/loops/learning.py`
>             'note':'Whole completed campaign, TRAIN only. Never read final.json, test directories or held-out trajectories.'}

### 11. technique: Plan-before-code gate: the optimizer must record a diagnosis (failure clusters with hypothesis, member tasks, and evidence pointing at a real message index in the parent's training traces) mapped to repair plugins with trigger, state change, expected behavior and at-risk tasks; plan refuses if plugins were already edited, and evaluation refuses without a recorded plan.
file: `evolution/src/dsh_evolve/loops/l6.py`
>         if delta['changed_active'] or delta['removed']:
>             raise ValueError('Record diagnosis and repair plan before changing the active plugins.')
file: `evolution/src/dsh_evolve/loops/l6.py`
>                 if not isinstance(index, int) or not 0 <= index < len(by_task[task]['messages']):
>                     raise ValueError('message_index must refer to an actual parent TRAIN message.')
file: `evolution/src/dsh_evolve/loops/l6.py`
>             raise ValueError('Run plan before implementing and evaluating this candidate.')
file: `evolution/src/dsh_evolve/loops/l6.py`
>                        'note': 'Hypotheses and predictions, not proven causes or effects.'}

### 12. technique: Tiered evidence that a harness edit took effect: plugin hook counts are self-reported, model-request matches prove exposure, runner receipts prove control, and task gains do not isolate causality; adoption also requires that every changed plugin was in the plan, and a removal counts only if the removed plugin had actually acted in the parent.
file: `evolution/src/dsh_evolve/loops/l6.py`
>             'interpretation': 'Trace references prove evidence exists, not understanding. Hook counts are self-reported; request matches prove exposure; runner receipts prove control; task gains do not isolate plugin causality.'}
file: `evolution/src/dsh_evolve/loops/l6.py`
>         observed_removals = [p for p, e in removal_evidence.items() if e['request_hits'] or e['control_receipts']]
>         effect = bool(report['observed_changed_plugins'] or observed_removals)
>         eligible = success(after) > success(before) and effect and changed <= planned
file: `evolution/prompts/L6.md`
> 采用条件：同批完整训练严格成功率提高，已计划的改动确实进入输入或控制路径。WebShop 主要指标为 score==1 的严格成功，平均奖励为辅助。运行器验证真实输入/控制证据；插件自述触发不能单独满足采用。纯删除修改需确认被删除能力在父版实际运行，删除后完整评测获益。单轮多个插件的联合收益不拆成各插件独立贡献。

### 13. technique: Extra adoption guards in later loops: every failed parent training task must be assigned to some cluster (an "unresolved" cluster is allowed); DBBench candidates are re-run on the next training batch and must not regress there; OSBench validation is a macro-average over mechanism families that must not fall.
file: `evolution/src/dsh_evolve/loops/l789.py`
>         if not failures<=assigned:
>             raise ValueError('Scan the complete failure index and group all failures; uncertain cases may be an unresolved cluster. Read representative full traces, not every trace mechanically.')
file: `evolution/src/dsh_evolve/loops/l789.py`
>             report['cross_batch_review']={'batch':nxt,'before':ca,'after':cb};eligible=eligible and cb>=ca
file: `evolution/src/dsh_evolve/loops/l789.py`
>             report['validation_family_macro']={'before':ma,'after':mb,'families':len(groups)};eligible=eligible and mb>=ma

### 14. technique: Selection-rule variants for harness search: L2 also requires a pre-fixed training replay subset not to lose score; L3 keeps up to three validation-good branches, prefers the less-explored archived parent, and changes the champion only on a strict validation gain.
file: `evolution/prompts/L1-L3.md`
> L2：在L1基础上，预先固定的训练回放子集总得分不降。
> L3：最多保留三个验证优良分支，优先继续较少探索的归档父版；进入归档不等于更新冠军，验证严格改善才更新冠军。不要求训练分数跨分支单调。
file: `evolution/src/dsh_evolve/loops/l123.py`
>    r['eligible_to_adopt']=bool(r['observed_changed_plugins']) and (len(archive)<3 or r['validation_after']>=min(e['validation'] for e in archive))
file: `evolution/src/dsh_evolve/loops/l123.py`
>    r['eligible_to_adopt']=r['eligible_to_adopt'] and r['validation_after']>=r['validation_before'] and (mode!='L2' or replay['after']>=replay['before'])

### 15. technique: Experience distillation is capped and skeptical: at most eight short lessons, keep what still holds and delete what results refuted, separate a candidate's joint effect from one plugin's contribution, never turn a correlation or one gain into a rule; the round learner sees up to two repaired, two regressed and two still-failing paired trajectories.
file: `evolution/prompts/INNER_PROMPT.txt`
> 保留仍成立的内容，改写适用范围，删掉被结果否定或重复的内容。区分一个候选的联合效果与某个插件的独立贡献；没有实际生效的修改不能总结为有效修复。不要把相关性或一次涨分写成规律。
file: `evolution/prompts/INNER_PROMPT.txt`
> 只输出不超过八条简短中文经验。用自然语言说清什么情况下该怎么做、什么时候不要这样做；不强制表格或专门模板，不写“证据链”等说明，不抄任务编号、答案、固定路径或商品编号。不能确定的结论直接说尚未确定。允许本轮没有新经验，保留必要的旧经验即可。
file: `evolution/src/dsh_evolve/loops/l789.py`
>         for outcome in ['repaired','regressed','unchanged']:
>             matches=[r for r in metrics['paired'] if r['outcome']==outcome]
>             if outcome=='unchanged':matches=[r for r in matches if not r['after']]
>             for pair in matches[:2]:

### 16. technique: The optimizer runs as one persistent coding-agent session driven turn by turn: each turn resumes the same session with a short continuation prompt, waits while an evaluation holds the lock, aborts if the conversation identity changes, and stops after three consecutive failed turns; completion is checked against the required evaluations, not a marker file alone.
file: `evolution/src/dsh_evolve/keeper.py`
>         continuation = f'继续本组 {project.cfg["rounds"]} 轮进化。读 experiment.yaml、AGENTS.md、progress.txt 和真实状态。保留有效评测，按配置策略采用，全部轮次结束后 finish。'
file: `evolution/src/dsh_evolve/keeper.py`
>                             if session and found != session:
>                                 raise RuntimeError('Conversation identity changed')
file: `evolution/src/dsh_evolve/keeper.py`
>                 if failures >= 3:
>                     raise RuntimeError('Three failed optimizer turns; repair the service then rerun to resume')
file: `evolution/src/dsh_evolve/keeper.py`
>         # A marker alone is not enough: verify the required completed evaluations.

### 17. technique: Prospective prediction check: before a candidate runs, a separate analyst gets the proposal, the plugin code diff and a seeded stratified sample of 8 failed and 4 successful parent training episodes, and predicts each episode's success; predictions are frozen before dispatch and later scored by inverse-probability-weighted Brier against a parent-persistence baseline.
file: `evolution/extensions/feedback/online_feedback.py`
>     for success, count in [(False, 8), (True, 4)]:
file: `evolution/extensions/feedback/online_feedback.py`
>         payload['proposal'] = proposal
>         payload['code_changes'] = '\n'.join(changes)
file: `evolution/extensions/feedback/prediction_outcomes.py`
>         'weighted_brier': sum(r['brier'] / r['sampling_probability'] for r in scored) / weight if weight else None,
>         'weighted_parent_persistence_brier': sum(r['parent_persistence_brier'] / r['sampling_probability'] for r in scored) / weight if weight else None,
file: `evolution/extensions/feedback/prediction_outcomes.py`
>             'Predictions remain analysis-only. No native execution, adoption or feedback is changed.',

### 18. technique: Trajectory attribution by an isolated analyst: it runs in a filesystem sandbox holding only its packet, must cite each failure mode with a message index and short exact quote, separate symptom from root-cause hypothesis, and give an unknown reason rather than an empty conclusion; a partial answer is kept and only the omitted observations are re-asked.
file: `evolution/extensions/feedback/semantic_worker.py`
> """Luna/high CLI attribution in a filesystem namespace containing only its packet."""
file: `evolution/extensions/feedback/semantic_worker.py`
>     """Keep a partial retrospective answer and ask only for omitted observations."""
file: `evolution/extensions/feedback/online_feedback.py`
>         visible = data if len(full) <= 16000 else {'feedback': full[:16000], 'truncated_to_shared_budget': True}

### 19. finding: Repairing the early target failures did not produce generalization: in one OS campaign, 6 of 7 registered target tasks went from failing all three trials to passing all three (18/21 failed episodes repaired), yet the final test was 30.56% against 31.02% for the same-protocol H0.
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> OS Sol6.1 medium前五轮登记7个目标题，最终6题从H0三遍失败变为三遍成功，只有train/0024仍三遍失败；对应18/21个原失败场次修复。但是最终测试30.56%，同协议H0为31.02%。这支持“早期目标被修好不等于泛化收益”，不支持声称全部语义问题已解决。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> 最近10轮该组只采用1次，冠军训练提高2个百分点，但候选成功任务集合仍出现10种。集合变化可能含模型输出波动，不等于10种新机制。平台期需要结合候选差异、干预覆盖、修复/回退及独立开发表现；不能从平坦曲线证明全局最优。
limits: one campaign (OS, Sol6.1 medium optimizer); authors say it does not support claiming all semantic problems are solved; unfinished experiments are not judged for convergence.

### 20. idea: A flat score curve in agent self-improvement is not convergence: there is no general "N rounds without gain" threshold; fix the early-failure set as a denominator, track repairs, relapses and new regressions, and diagnose the plateau to a module (observation, proposal, selection or experience) before changing the search space.
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> 没有一个通用的“连续N轮不涨＝收敛”阈值。先声明预算和观察窗口，再结合下列信号；中断、额度耗尽或评测失败属于执行停滞。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> **早期失败必须固定分母。** 把初始失败集合记为F0，逐版区分未修复、暂时修复后复发、稳定修复，同时另列新回归。失败类别后移不必然变坏：前段成功会让更多任务暴露后段问题，因此阶段到达率与条件失败率必须一起看。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> **平台期诊断要落到模块。** 没看见问题先改观察；知道问题但方案雷同先改提案；目标能修但总收益被误伤抵消先改适用边界和选择；预测与结果反复冲突先改经验。只有证据支持修改面表达不了目标机制，才扩大搜索空间。

### 21. idea: Traces are a direction signal, not a gradient, and learned experience should be judged by whether it changes the next round's decisions and cuts wasted attempts; an adopted change does not make its stated cause true.
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> **日志是梯度吗？** 这是有用的类比，但原始日志不是梯度。 日志经证据筛选和归因，提供“可能该往哪里改”的方向信号；配对评测提供局部改动的效果反馈。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> 只有显式估计不同编辑方向的效果敏感性或交互，并用它控制更新，才有更强的二阶解释。当前L8是文本学习与传递，没有计算曲率。 经验条目要保留条件、动作、结果、反例与失效条件；评价标准是它是否改变下一轮决策并减少无效尝试。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> **需要改进：**采用不能自动转写为原因成立的成功经验。 文本经验送达不等于改变了后续行为。 分数前几名、组件库、行为互补Archive是三件事。

### 22. idea: A starting harness is a prior that saves search but can lock later edits near its structure, so report starting score, increment and prior search cost separately; and file, plugin or line counts are not a measure of a harness's capacity or mechanism diversity.
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> 强起点实验和H0实验的信息与累计预算不同；不能只用最终分数解释更新算法优劣。 比较同父版下的新增收益、跨题覆盖与干扰；必要时允许删减或重新组合，不只追加。
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> | Harness起点 | 已有Harness是能力先验，也改变可到达的后续修改路径。 | 分别报告起点成绩、增量和先前搜索成本；同父版配对比较后续方法。 |
file: `docs/ARCHITECTURE-LAB.zh-CN.md`
> 文件数、插件数和代码行数不是有效容量或机制多样性的可靠替代。相同代码长度可以有完全不同的作用范围。 记录本轮编辑算子、触发范围和行为差异，而不只记录改了哪些文件。

### 23. finding: A local reproduction of the Life-Harness harness on τ²-Telecom with a GLM user simulator raised success from a 37/120 baseline to 69/120 with the full harness.
file: `docs/METRICS.md`
> The newer Telecom built-in Life-Harness reproduction uses a GLM user: baseline 37/120 and full 69/120. The earlier DSH H0 value 52/120 belongs to another runtime and remains separate. This reproduction is not a certified evaluation of the paper-final evolved bundle.
limits: GLM-5.3-Flash user differs from the paper's DeepSeek-V4-Flash user; not a certified evaluation of the paper-final evolved bundle; the 52/120 DSH H0 value is from another runtime and not comparable.

### 24. instance: Harness comparisons must account for extra information access and auxiliary model calls: the released Telecom harness carries 30 inherited prompt/description/schema/result/memory surfaces plus five custom registrations, and its runtime adds auxiliary review calls and account-fact access (unmeasured).
file: `docs/RUNNING.md`
> The released composition contains 30 inherited prompt/description/schema/result/memory surfaces and five custom registrations. The actual runtime additionally performs auxiliary review. Preserve these features when reproducing the reported result, and account for their information access and model calls when comparing methods.
file: `docs/REPRODUCING.md`
> | Telecom | Matching Tau2 two-role environment, tasks, GLM user and interface permissions | Account-fact access and auxiliary review are extra capabilities and must remain declared |
