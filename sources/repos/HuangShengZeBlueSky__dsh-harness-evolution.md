---
repo: HuangShengZeBlueSky__dsh-harness-evolution
url: https://github.com/HuangShengZeBlueSky/dsh-harness-evolution
commit: 0adcc26e7e5259ab1ca13a0a21650126969d5bd2
studied: 2026-11-16
files_read: [README.md, LEADERBOARD.md, docs/METHOD.md, docs/METHODS.md, docs/SCALING-METHOD.md, docs/ARCHITECTURE-PILOT.md, results/research/README.md, evolution/prompts/L4-L5.md, evolution/src/dsh_evolve/loops/loop_policy.py, evolution/src/dsh_evolve/loops/l45.py, evolution/src/dsh_evolve/loops/learning.py]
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
