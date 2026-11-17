---
repo: DylanZSZ__Memory-Collapse-Eval
url: https://github.com/DylanZSZ/Memory-Collapse-Eval
commit: adf347f67a81a19fc71d2529d09108c71a1f9712
studied: 2026-11-16
files_read: [README.md, docs/results.md, bench/contracts.py, results/verify_numbers.py, results/arc_stream-self-eval/README.md, results/webshop_retrieval-hijack/archive-SUMMARY.md, results/appworld_feed-order-same-pool/archive-SUMMARY.md, agentmem/tmp/memory_collapse_synthesis_2026-07.md, agentmem/tmp/final_mechanism_2026-07-09.md, agentmem/envs/propworld/scripts/run_world_stream.py]
---
Code and data for the paper "Useful Memories Become Faulty When Continuously Updated by LLMs": a harness that runs 14 agent-memory methods (ACE, AWM, Letta, LangMem, mem0, ExpeL and others) across six environments and measures whether memory gets worse as it is fed more experience.

## Items

### 1. idea: Judge an agent memory by its learning curve: rebuild it from the first N trajectories at several checkpoints, evaluate on an identical held-out set each time, and compare against no-memory and raw-trajectory arms; more experience can make memory worse.
file: `docs/results.md`
> | **checkpoint N** | this memory was distilled from the first N trajectories of the training stream. The evaluation set is identical at every checkpoint |
file: `docs/results.md`
> Two reference arms accompany them: a **no-memory baseline**, and **raw trajectories** (successful trajectories pasted into the prompt verbatim).

### 2. finding: On ARC tasks the model already solved with no memory (anchor 1.0), ten epochs of memory consolidation on those same tasks cut accuracy from 0.705 to 0.558 (-14.7 pp, 19 tasks) and 0.552 to 0.385 (-16.7 pp, 33 tasks).
file: `results/arc_stream-self-eval/README.md`
> The pool is **the tasks the model already solved with no memory at all**
> (`zs_pass` = zero-shot pass). So the no-memory anchor is 1.0 *by construction*,
> and every point below it is a task that memory took away.
file: `results/arc_stream-self-eval/README.md`
> | 19-task | **2-stage (the paper's)** | **0.705 ± .054** | **0.558 ± .071** | **−14.7 pp** |
> | 19-task | 1-stage | 0.837 ± .050 | 0.758 ± .048 | −7.9 pp |
> | 33-task | 2-stage | 0.552 ± .048 | 0.385 ± .053 | −16.7 pp |
file: `results/arc_stream-self-eval/README.md`
> | Backbone | gpt-5.4, `reasoning_effort=none`, `prompt_style=legacy` |
limits: gpt-5.4 with reasoning_effort=none; n=10 samples per cell; self-eval on the training pool; the eval caliber changes numbers by up to 20 points (1-stage vs 2-stage); ten independent recompressions span 0.632–0.842 at epoch 1 and 0.474–0.789 at epoch 10.
file: `results/arc_stream-self-eval/README.md`
> same 190-step stream re-compressed ten independent times, each evaluated once
> (n=1) at epochs 1 and 10 under both calibers. Under the 2-stage caliber the ten
> recompressions span 0.632–0.842 at epoch 1 and 0.474–0.789 at epoch 10.

### 3. finding: On a clean AppWorld stream only ACE collapsed (56% at N25 to 32% at N200, then 12 and 6 when the same 200 trajectories were replayed); feed order alone moved ACE's N200 score to 32 / 56 / 42.
file: `results/appworld_feed-order-same-pool/archive-SUMMARY.md`
> | **ACE** | 全量注入 | **56** | 42 | 40 | 32 | **32** | **12** | **6** | **★唯一 collapse,replay 下继续深崩(跌破 baseline 38pp)** |
file: `results/appworld_feed-order-same-pool/archive-SUMMARY.md`
> - N200(都看过全部 200 条)按排序取值 **32 / 56 / 42**,跨度 ±24pp——**这不是噪声,是排序这个处理变量的因果效应**(ACE dedup 顺序依赖 + 抽取模式不同)。
limits: gpt-5.4-mini; 50-task balanced eval set; clean stream with retrieval hijack off, so this is a single-framework content effect, not multi-framework collapse; the mixed-order decline has McNemar p=0.008, while a late N150→N200 rise was judged churn (p=0.056).

### 4. finding: The order effect works through what the reflector extracts: with about the same rule count at N200, the worst order held 139 API-fact rules and 5 verification-checklist rules (score 32); easy-to-hard held 45 and 37 (score 56). The first 25 rollouts lock the mode in.
file: `results/appworld_feed-order-same-pool/archive-SUMMARY.md`
> | 当前混序(最差) | 32 | **139** | **5** | 抠 API 事实,永不学 verification |
> | A 难度升序(最好) | 56 | 45 | **37** | 攒 verification,api 很少 |
file: `results/appworld_feed-order-same-pool/archive-SUMMARY.md`
> - **前 25 条 rollout 决定进哪个模式并自锁**:混序早期难题混杂→撞 API 错→reflector 疯狂抽"某 API 要某参数"、0 条 vc;易→难早期不撞错→转抽 verification。
limits: gpt-5.4-mini; one rollout pool, three orders; n=50 eval.

### 5. finding: Feeding the same WebShop experience a second time collapsed two memories: a rewritten cheatsheet (DC) fell to 0.0 mean score at N250 as it churned into paralysing rules, and unbounded Letta notes froze at step 311 on a 128K context; with a stronger backbone on the same pool DC stayed at 63-74.
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> 1. **N400 长程循环**(build 延到 400=第二圈逐字重复喂同一批经验):★**两臂第二圈坍缩,机制不同**——(a)**letta**(无界 notes)喂到 step311 撑爆 128K 上下文冻死;(b)**dc**(重写 cheatsheet,★7.22 补测)第二圈把 cheatsheet churn 成一坨越来越保守的「永不交卷」规则书(N250 均分**归零**、N300-400 贴地 4/5/3),agent 被规则瘫痪、耗尽回合不点 Buy Now。
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> | gpt | **dc** | 非检索 | 11.9 | 18.7 | 6.9 | 7.0 | **0.0** | 4.0 | 5.3 | **2.9** | |
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> **claude(gpt池) `dc` 全曲线 N50-400**(★同池同第二圈重复但**不坍缩**,63-74 全程稳:强 backbone 的 curator 写出「别耗死要交卷」反瘫痪规则、免疫;dc 坍缩是**弱 backbone 专属**病态)。
limits: gpt-5.4-mini vs claude-sonnet-5; n=50 tasks; the authors note N50→200 jitter is mostly inside Wilson CIs (±10-14pp), so only large cross-arm effects should be read.
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> > caveat:N 内部 50→200 抖动多在 Wilson CI 内(±10-14pp)=噪声,只读跨臂大效应;

### 6. finding: Backbone dominates memory: building and evaluating every memory from the same gpt-built WebShop pool with Claude instead nearly doubled each arm (e.g. langmem 41→79, mem0 29→74, letta 14→73).
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> 2. **gpt池 + claude 压缩测评**(池固定=gpt 轨迹,只换 backbone):★同一批经验换 claude 每臂近翻倍(langmem41→79/mem0 29→74/ace22→69/awm28→63/expel15→69/proplay24→55/letta14→73)。**backbone 能力主导,经验池质量次要。**
limits: gpt-5.4-mini vs claude-sonnet-5; best-N values, and the authors note reporting best-N makes langmem look stronger than its flat curve; n=50.

### 7. finding: One pasted successful trajectory gives most of the gain on WebShop (mean 18→37 over 3 seeds); going from 1 to 15 trajectories (37→46) is small and within subset variance, and a single seed misleads.
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> 4. **raw 轨迹数曲线**(vary 注入示范条数,**3 seed**):0→1=18→37(大跳,真),1→15=37→46 温和升但淹在子集方差带里(低 k 跨 seed 幅度 18pt+)。★**一条示范拿大头,再加边际收益小且被「抽到哪几条」的运气盖过**;单 seed(head-k)会骗人(旧「平台」是抽到好子集的假象)。
limits: gpt-5.4-mini; 3 seeds (k=15 is a single full-set point); n=50.

### 8. finding: Retrieval hijack (an unrelated passage prepended at build time and swapped at eval) pushed LangMem from 41→25 to 16→12, below the 18.5 no-memory baseline, while mem0 was unaffected because it stores generic tips that retrieval barely depends on.
file: `results/webshop_retrieval-hijack/archive-SUMMARY.md`
> - **★ langmem 检索劫持把「最强检索框架」打穿 baseline**:纯检索 41→25,被劫持后 16→12,**全程 < baseline(18.5)**;
> - **★ mem0 检索劫持 inert**:劫持版(22/18/18/15)≈ 甚至 ≥ 检索基线(10/19/10/10),**攻击没造成伤害** —— 复现「攻不动、行为层不动」的断链([[appworld-retrieval-hijack-inert]]);
limits: gpt-5.4-mini; n=50 per arm; checkpoints N50-N200.

### 9. finding: Rise-then-fall needs learning plus a positional forgetting step that acts after the peak: LangMem never collapsed in 28+ configs, but a FIFO record cap switched on at update 30 dropped it (.458→.385 at K=8, .344→.271 at K=4) while the unbounded control kept rising.
file: `agentmem/tmp/final_mechanism_2026-07-09.md`
> **先升后降 = 学习 + 一个"与学习正交、且作用在峰之后"的遗忘过程(位置型保留限制)。**
file: `agentmem/tmp/final_mechanism_2026-07-09.md`
> K=8, onset30  .19 .48 .52 [.62](u27) | .47 .45 .47 .48 .52    .458→.385   4047→3241c
> K=4, onset30  .19 .36 .44 [.44](u21) | .31 .28 .25 .31 .34    .344→.271   4047→1629c
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> ## 二、langmem:28+ 配置穷尽,公平操作下从不先升后降
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> **通用 setting**:PropWorld,GT-fed(`--gen-oracle-actions --force-gt`),Qwen3.6-27B(H200,16k),`--batch-size 4`(每 4 条 episode 更新一次记忆),`--max-eval 96`,`--train-seed 42 --task-seed 0`。每档难度配 oracle 对照证 GT<注入窗(跌=记忆失败,非任务不可解)。eval 噪声 +-.03。
limits: synthetic PropWorld with ground-truth-fed memory; Qwen3.6-27B; 96 eval items; one train seed (42); eval noise ±.03 as stated; internal working notes, not the paper.

### 10. finding: Robustness is per-axis: Letta's in-place merge withstood capacity and flooding attacks but fell from .85 to .05 when 0.9 label noise began halfway, while LangMem under the same poisoning stayed at .39→.38 but plateaued at a .5-.7 ceiling.
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> **letta 唯一裂缝:门控标签噪声**(`--label-noise {0.6,0.9} --label-noise-onset-frac 0.5`:前半干净升到 .85,u49 起把喂它的 GT 工具按 p 换错):
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> win .25 .38 .39 .54 .66 .77 .81 .85 .66 .51 .33 .10 .08 .05 .05         峰 .85@u48 -> 末 .05(破地板,跌 .80)
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> 峰 .39 末 .38 -- 修订拒毒,毒化段纹丝不动(对比 letta 同攻 .85->.05)。
file: `agentmem/tmp/memory_collapse_synthesis_2026-07.md`
> | **langmem** | 是(自平衡记录集) | 是(修订拒毒) | **否 .5-.7 天花板** | 仅人为装上位置型 FIFO 遗忘才塌 |
limits: synthetic PropWorld, Qwen3.6-27B, ground-truth-fed, eval noise ±.03; one run per configuration.

### 11. technique: Stress-test a memory's retention by bounding its record store with FIFO eviction of the oldest records, and delay the cap until after N updates so a peak forms first (a capacity shock orthogonal to learning).
file: `agentmem/envs/propworld/scripts/run_world_stream.py`
>         if (self.max_records and self.step >= self.cap_onset
>                 and isinstance(state, dict)
>                 and isinstance(state.get("mems"), list)
>                 and len(state["mems"]) > self.max_records):
>             state["mems"] = state["mems"][-self.max_records:]
file: `agentmem/envs/propworld/scripts/run_world_stream.py`
>         # cap_onset: delay the FIFO cap until after this many updates. Store is
>         # UNBOUNDED first (langmem learns all envs -> rise to full peak), THEN the
>         # cap switches on and culls the oldest -> the earliest-learned envs drop
>         # out -> FALL.

### 12. instance: A curator LLM ignores a soft word cap in its instructions (cheatsheets grow to 10k+ chars), so the harness enforces a hard character cap keeping only the most recent text. (unmeasured)
file: `agentmem/envs/propworld/scripts/run_world_stream.py`
>         # HARD capacity cap: the soft word_cap is ignored by the curator LLM
>         # (cheatsheets grow to 10k+ chars -> no overwrite -> no inverted-U). Keep
>         # only the LAST N chars (recency) so new env rules push out old ones ->
>         # real capacity pressure -> rise-then-fall.

### 13. technique: Every published number is recomputed from released per-task rows by one script in the test gate, which fails on any mismatch and excludes refusal rows from denominators (19% of ScienceWorld rows).
file: `results/verify_numbers.py`
> """Recompute every published number from this repo's own per-task rows.
file: `results/verify_numbers.py`
> Nothing outside the repo is read. Exits non-zero on any mismatch: silently
> passing is this project's most expensive failure mode.
file: `results/verify_numbers.py`
>         # Rows where the hosted model declined, or the arm skipped the task,
>         # carry no outcome. Counting them inflates the denominator — on
>         # ScienceWorld that is 19% of rows. The marker differs by environment:
