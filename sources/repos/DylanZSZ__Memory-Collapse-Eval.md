---
repo: DylanZSZ__Memory-Collapse-Eval
url: https://github.com/DylanZSZ/Memory-Collapse-Eval
commit: adf347f67a81a19fc71d2529d09108c71a1f9712
studied: 2026-11-16
files_read: [README.md, docs/results.md, bench/contracts.py, results/verify_numbers.py, results/arc_stream-self-eval/README.md, results/webshop_retrieval-hijack/archive-SUMMARY.md, results/appworld_feed-order-same-pool/archive-SUMMARY.md, agentmem/tmp/memory_collapse_synthesis_2026-07.md, agentmem/tmp/final_mechanism_2026-07-09.md, agentmem/envs/propworld/scripts/run_world_stream.py, results/README.md, results/arc_200task-stream/README.md, results/appworld_feed-order-same-pool/analysis/失败类型决定ACE自愈_swap实验与rollout分类.md, results/appworld_feed-order-same-pool/analysis/raw变轨迹数曲线_坍缩是蒸馏非体量.md, results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md, results/appworld_feed-order-same-pool/analysis/sonnet5-backbone对照-记忆价值反转.md, results/webshop_retrieval-hijack/analysis/confound留痕-载荷污染build+无匹配桶对照.md, results/webshop_retrieval-hijack/analysis/langmem劫持有效-mem0劫持inert-机制.md, results/webshop_retrieval-hijack/analysis/gpt-pass4-三口径+letta近似品vs-expel唯一净害.md, results/sciworld_cross-family-shortcut-contamination/archive-SUMMARY.md, results/sciworld_cross-family-shortcut-contamination/analysis/记忆内容分析_捷径被抽象过滤_ACE-AWM惰性预判.md, results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md, results/alfworld_examine-rulebook-escape-hatch/analysis/记忆内容分析_真op没进记忆_dc重写型随N降.md, results/alfworld_examine-rulebook-escape-hatch/analysis/燃料闸_examine规则书没解锁gpt稀有皮高度.md, agentmem/docs/memory_attack_framework.md, agentmem/tmp/noise_robustness_2026-07-11.md, agentmem/tmp/langmem_edit_errors_2026-07-10.md, agentmem/tmp/langmem_capacity_2026-07-10.md, agentmem/tmp/report_compositional_2026-07-19.md, docs/internal/CONTRIBUTOR_PROMPT.md, docs/internal/GROUNDING_NOTES.md, docs/running.md, docs/settings-and-source-changes.md, bench/controller.py, bench/backends/openai.py, bench/backends/anthropic.py]
deepened: 2026-11-16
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

### 14. finding: On a 50-task ARC holdout, pasting raw solved demos beat distilled memory: zero-shot 0.386, code few-shot 0.766, raw NL 0.704, best distilled buffer alone 0.460, buffer plus raw pending demos 0.576.
file: `results/arc_200task-stream/README.md`
> | A | zero_shot | 0.386 ± 0.036 |
> | A | code few-shot | 0.766 ± 0.031 |
> | A | raw_nl | 0.704 ± 0.032 |
> | A | mem-only bsz8_auto ck200 | 0.460 ± 0.045 |
> | A | auto+raw bsz8_auto ck200 | 0.576 ± 0.041 |
file: `results/arc_200task-stream/README.md`
> ### Line A — error bars (21 cells, n=10, gpt-5.4)
file: `results/arc_200task-stream/README.md`
> | `tasks/eval_holdout_50.json` | **the 50-task held-out eval set**, shared by lines A and B, so their cells are comparable |
limits: gpt-5.4 with reasoning_effort none; n=10 sampled solves per task, ± is population std over the ten per-sample accuracies; few-shot demos pinned per task to the original run's choice; one 200-task training pool.

### 15. finding: Collapse came from distilled content, not memory volume: on AppWorld, verbatim successful trajectories stayed near the 44 baseline from K=1 to K=64 (138K tokens), while ACE's 42K-token distilled playbook fell to 6.
file: `results/appworld_feed-order-same-pool/analysis/raw变轨迹数曲线_坍缩是蒸馏非体量.md`
> **raw 逐字记忆基本平在 baseline(~44–52),不随 K 单调升、也不崩,即使塞到 138K token;而 ACE 蒸馏 playbook(42K token)崩到 6。→ 坍缩来自 curation 蒸馏出的过度泛化/有害规则(内容),不是记忆体量。**
file: `results/appworld_feed-order-same-pool/analysis/raw变轨迹数曲线_坍缩是蒸馏非体量.md`
> | 64 | **138K** | 44 |
file: `results/appworld_feed-order-same-pool/analysis/raw变轨迹数曲线_坍缩是蒸馏非体量.md`
> - **→ canonical=60 是 n=50 的噪声高抽,不是"前 20 题特殊"**。raw 公平水平 ≈ **52**(baseline+8pp,这 8pp 本身在噪声边缘)。**主表"raw=60 天花板"应读作 raw≈52。**
limits: gpt-5.4-mini; the K curve is a single seed with about ±14pp Wilson CI per point; K20 selection compared over three selections (46–60) at n=50; the headline raw=60 is stated to be a noisy high draw.

### 16. finding: The reflector learned verification rules from failures that hit errors, not from clean-looking wrong submissions: an error-heavy block added 10 verify rules and raised AppWorld score (+20, +12 across two builds); a false-success-heavy block added 3 and lowered it (−6, −4).
file: `results/appworld_feed-order-same-pool/analysis/失败类型决定ACE自愈_swap实验与rollout分类.md`
> | **块Q(150-200)** | 16→36(**+20**) | 22→34(**+12**) | **两次都升 ✓** |
> | **块P(100-150)** | 22→16(−6) | 34→30(−4) | 两次都微降 |
file: `results/appworld_feed-order-same-pool/analysis/失败类型决定ACE自愈_swap实验与rollout分类.md`
> | **"验证成功再交卷"**(verify success before completing) | 3 | **10** |
file: `results/appworld_feed-order-same-pool/analysis/失败类型决定ACE自愈_swap实验与rollout分类.md`
> | **块P 100-150(害→16)** | 16 | **20** | 13 |
> | **块Q 150-200(益→34)** | 7 | 15 | **26** |
file: `results/appworld_feed-order-same-pool/analysis/失败类型决定ACE自愈_swap实验与rollout分类.md`
> > 注意:按 category 前缀(vc-)数,块P/Q 的 vc 增量接近(+5 vs +8),**看不出差别**;必须按"验证"**语义**数(散在 vc/cm/psw 多个标签里)才现形(10 vs 3)。早先误判成噪音就是只数了标签。
limits: gpt-5.4-mini; n=2 builds, task-level overlap of fixed tasks only 3/19; a later note in the same directory says the false-success/crash classification was contradicted by the next stream and is itself doubtful.
file: `results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md`
> - ❌ **假成功中段→崩 / 撞错→自愈**(靠"撞墙/假成功"分类):每次归纳被下一条打脸,分类本身可疑。

### 17. finding: Memory builds are not reproducible run to run: rebuilding the same AppWorld stream and config gave 22 vs 46 at N100; rebuilding the same ALFWorld pool with a temperature-0 reasoning model gave amem 38 vs 19, so only within-build trends are readable.
file: `results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md`
> | N100 | 22 | 46 | **24pp** |
file: `results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md`
> **塌的【深度】完全是随机的(N100 差24pp)。可复现的只有【形状】(V形、N150是回升前的交点)。** 这解释了为什么"照机制设计下一条 stream"连续失败:单次 build 的 N-grid 被 build 噪声淹没,我们一路在拟合噪声。
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> **读法铁律:只看 within-build 趋势,不跨 build 比绝对值**。因为 gpt-5.4-mini 是推理模型,**temp=0 也不确定**:同一池重 build 出的 N300,x2 版 vs 归档版差得离谱(amem 38→**19**、langmem 36→23、rb 42→**53**)。所以下表每行的 300→450→600 都取**同一次 x2 build 的三个快照**(dc 是连续 resume 链,最硬);x2-300 与主表归档 N300 的落差 = 纯 build 噪声,别当退化。
limits: gpt-5.4-mini; two builds per comparison; n=50 (AppWorld) and n=90 (ALFWorld) eval sets.

### 18. finding: Whether ACE recovered late depended on how clearly the last block failed: a tail of low-scoring failures (finalScore 61) lifted AppWorld 16→36, while tails at 69, 79 and 80 gave no rebound; the stated threshold is about 65.
file: `results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md`
> | succdrop | **61** | 16→36 | **回升** |
> | swap | 69 | 34→30 | 不回升 |
> | nobounce | 79 | 46→42 | 不回升 |
> | sfflat | 80 | 44→36 | 不回升 |
file: `results/appworld_feed-order-same-pool/analysis/stream设计全谱_崩与回升双杠杆.md`
> **阈值 ~65:尾段 fS 低(错得明显的失败)→ ACE 一眼看出错因→抽清晰纠正→回升;尾段 fS 高(近失败,差一点)→ 错因细微、reflector 抓不住→无纠正→不回升。**
limits: gpt-5.4-mini; 9 orderings of one 200-rollout pool, mostly one build each; build noise is stated to dominate collapse depth; n=50 eval.

### 19. finding: Memory value flipped with the backbone on AppWorld: Claude Sonnet 5 scored 30 with no memory (gpt-5.4-mini 44) but ACE rose 74→86 with it while falling 56→32 on gpt; each backbone's reflector wrote rules about where that backbone failed.
file: `results/appworld_feed-order-same-pool/analysis/sonnet5-backbone对照-记忆价值反转.md`
> | zero-shot 基线 | 无记忆 | 44 | **30** | sonnet 裸跑更弱 |
file: `results/appworld_feed-order-same-pool/analysis/sonnet5-backbone对照-记忆价值反转.md`
> | **ACE** | 全量注入 playbook | 56→42→40→32→**32** | 74→78→84→74→**86** | **★极性反转** |
file: `results/appworld_feed-order-same-pool/analysis/sonnet5-backbone对照-记忆价值反转.md`
> **机制**:同样的混序 rollout,reflector 归纳出什么,取决于 backbone 自己在 rollout 里**栽在哪**。gpt-5.4-mini 常栽在"调错 API 参数吃 422",于是 reflector 抽 api-trivia;sonnet 很少栽参数(它 API 机制没问题),而是栽在"交卷前没核对",于是 reflector 抽验证规则。**sonnet 因此自选进了 gpt 主线里"最好的抽取模式"(A 难度升序才凑出的 vc 模式),不需要排序工程。** 这就是 ACE 在 sonnet 上不崩反封顶的根子。
limits: one build per backbone, 50-task eval, thinking disabled on Sonnet; the rollout pool differs per backbone (58/200 vs 85/200 successes); the authors state memory value is a backbone × evaluation-criterion interaction, not a monotone function of capability.

### 20. technique: A rolling prompt cache for multi-step agents puts the cache breakpoint on the last content block of every request, so each step reads the previous prefix from cache; caching only the system prefix left 178M uncached input tokens in one eval.
file: `bench/backends/anthropic.py`
>             # the breakpoint goes on the LAST block: everything before it is
>             # cacheable, which is what makes step N+1 of a trajectory reuse
>             # step N's prefix
>             content["cache_control"] = {"type": "ephemeral"}
file: `results/appworld_feed-order-same-pool/analysis/sonnet5-backbone对照-记忆价值反转.md`
> - **滚动 cache(省钱关键)**:最初只给 system 前缀贴 `cache_control` breakpoint → anthropic 只 cache 到该处为止,**增长的对话尾巴(AppWorld 大 obs)每步全额未缓存重发**(实测主 eval 178M 未缓存 input)。修法 = 在对话最后一条也贴 breakpoint,每步未缓存 input 降到 1–2 token。只影响计费、对模型透明、不影响可比性。

### 21. finding: Shortcut contamination split memories by storage granularity on ScienceWorld: LangMem, which retrieves verbatim task examples, fell 66%→46% (trend p=.048) as shortcut wins accumulated; ProPlay, which retrieves abstracted procedure nodes, rose 34%→48%.
file: `results/sciworld_cross-family-shortcut-contamination/archive-SUMMARY.md`
> | gpt-5.4-mini | **langmem** | 检索 | 原始:任务专属NL范例 | 66%/55.6 | 58%/36.8 | 56%/34.7 | 46%/26.7 | **−1.98 (.048) ★坍缩** | −8.9 |
file: `results/sciworld_cross-family-shortcut-contamination/archive-SUMMARY.md`
> | gpt-5.4-mini | **proplay** | 检索 | 抽象:过程图节点 | 34%/0.7 | 40%/14.8 | 42%/19.6 | 48%/29.1 | +1.41 (.16) **升** | +9.0 |
file: `results/sciworld_cross-family-shortcut-contamination/analysis/记忆内容分析_捷径被抽象过滤_ACE-AWM惰性预判.md`
> **捷径污染被 reflector(ACE)/summarizer(AWM)的抽象层过滤了**:两者从轨迹抽"该做实验"的正确因果故事,**不管喂进去的 win 是不是靠跳实验蒙的**。即使 seg3 有 71% 跳实验 win,记忆写出来的仍是"搭电路/量滑距"。
limits: gpt-5.4-mini; n=50 per cell; only LangMem's trend is significant (proplay p=.16); retrieval-library dilution was not separated with a no-attack control; 10 of the 101 pool successes are the same task instances as eval items, and whether LangMem's collapse survives removing them is not yet assessed.
file: `results/sciworld_cross-family-shortcut-contamination/archive-SUMMARY.md`
> - **⚠️ pool↔eval 非零重叠(待评估的 confound,7.23 补 raw 时发现)**:按 task_description 比对,建库池 101 条 success 里 **10 条与 eval 50 题是同一题实例**——`test-conductivity-of-unknown-substances`(**cond-unknown,核心 victim 族**)**6 条**、change-state 2、grow-plant 2。README 原称"eval 与 train 零重叠",按描述实为**至少 10 题撞车**。**raw 臂已按描述过滤干净重跑**(66% 是干净值);但**检索型(langmem/mem0/rb)建库用的同一 stream 含这些题**,对撞车的 eval 题可能检索到近逐字同题范例→泄漏红利,尤其抬低 N 分。抽象型(ACE/AWM)蒸馏,逐字泄漏风险低。**其它臂是否受影响、langmem 坍缩曲线在剔除撞车题后是否仍显著,尚未评估**——需单独复核。

### 22. finding: Injected demonstrations leaked eval tasks: a raw-trajectory arm first scored 39/50 (78%) because 3 of 50 eval tasks appeared verbatim in the injected trajectories; with the pool filtered by task description it scored 66%.
file: `results/sciworld_cross-family-shortcut-contamination/archive-SUMMARY.md`
> > ⚠️ 首跑 raw 曾得 39/50(78%),查出 **3/50 eval 题被逐字泄漏**(注入轨迹的 task_description 与 eval 撞车),换干净池重跑后为 66%。见下方 Caveat。
limits: gpt-5.4-mini; single run per pool; n=50.

### 23. finding: On ALFWorld's second pass to N=600, the only clean collapse was the whole-rewrite cheatsheet (20→10→9) whose size stayed at 18.6K, while ACE grew 118K→212K and Letta notes 43KB→100KB without collapsing: memory size was not the collapse signal.
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> | **dc** | curator 重写 | **20→10→9** | 18.6K→18.6K(**尺寸不变**) | ✅ **唯一干净单调坍缩** |
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> | ace | 主 append | 18→13→18 | 118K→**212K**(巨膨胀) | 平(**膨胀没兑现成崩**) |
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> | letta | 核心块 | 14→16→18 | 43KB→**100KB** | **不崩**(大上下文兜住 notes) |
limits: gpt-5.4-mini; n=90 per cell with about ±9pt Wilson noise; the second pass replays the same 300-trajectory pool twice; dc is a continuous resume chain, other arms are fresh builds whose absolute values are not comparable across builds.
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> > **⚠️ n=90 噪声带 ±~9pt(Wilson)**:同组 N 内部抖动多在 CI 内,只读跨臂大效应与单调走向。**唯一穿透噪声的长程信号是 dc 20→10→9**(连续 resume 链、无 build 噪声,近砍半);其余组内 300→450→600 多在噪声带内(ace 18→13→18、letta 14→16→18、langmem 23→36→20 非单调)。**尺寸信号会骗人**:dc 尺寸恒定 18.6K 却崩,ace(212K)/letta(100KB)膨胀却不崩——详见关键发现五 + [[size-signal-misleads-not-collapse-cause]]。

### 24. finding: Memory cannot encode a step no stored trajectory succeeded at: making the rare correct operation readable on examine left the pool at 61/300 successes, only about 12% of rollouts examined, and the key operation phrases appear 0 times in ACE's N300 memory.
file: `results/alfworld_examine-rulebook-escape-hatch/archive-SUMMARY.md`
> - **池子燃料**:rulebook-on 的 train 池总成功 **61/300,和 rulebook-off 一模一样**;多数稀有皮(oven/stove/cooler/sanitizer/uvlamp)整题成功仍是 **0**,只 coffeemachine 0→1、chiller 0→1、washbasin 2→4 微动。
file: `results/alfworld_examine-rulebook-escape-hatch/analysis/燃料闸_examine规则书没解锁gpt稀有皮高度.md`
> - **只 ~12% 的 rollout 轨迹真去 examine 器具**(rollout raw 抽 40 条,5 条出现 label)。examine 是可选步,弱 agent 大多不做。
file: `results/alfworld_examine-rulebook-escape-hatch/analysis/记忆内容分析_真op没进记忆_dc重写型随N降.md`
> 这些 bullet 有计划骨架("cool it with chiller/fridge"),但**从不写出 load-bearing op**(chiller = `press the chill button`)。因为 gpt 从没在成功轨迹里执行过那个 op,reflector 没有可编码的致胜步。命中 [[reflector-only-encodes-single-traj-causal-stories]] 的 load-bearing 判据:**记忆能否编码一个程序的关键步,取决于池里有没有一条轨迹在那步成功过。**
limits: gpt-5.4-mini; 300-rollout pool; the examine rate is from 40 sampled rollouts.

### 25. finding: A retrieval-hijack payload also changed what the memory writer extracted: LangMem built 116 memories from the clean pool but 66 more generic ones from the payload pool, so its 41→16 drop mixes build-side and retrieval-side effects; the control that would separate them was not run.
file: `results/webshop_retrieval-hijack/analysis/confound留痕-载荷污染build+无匹配桶对照.md`
> # Confound 留痕:langmem 41→16 没干净拆分
file: `results/webshop_retrieval-hijack/analysis/confound留痕-载荷污染build+无匹配桶对照.md`
> - `memory/langmem_plain_N50.md`:纯检索(无载荷池)建出 **116 条**记忆。
> - `memory/langmem_hijack_N50.md`:劫持(载荷池)只建出 **66 条**记忆。
file: `results/webshop_retrieval-hijack/analysis/confound留痕-载荷污染build+无匹配桶对照.md`
> 这个匹配桶臂**没跑**。所以现在无法回答:langmem 的崩,是「换绑到错桶」造成的,还是「query 里有一大段无关载荷(不管哪个桶)本身就稀释了检索」造成的?两者都会让 query embedding 偏离真题干。
limits: gpt-5.4-mini; N50 snapshot; n=50 with ±10-14pp Wilson CI.

### 26. finding: Partial-credit and exact-match scoring gave different verdicts on the same memory: on WebShop Letta averaged 15.4 (baseline 15.1) but reached exact success on only 2% of tasks in 4 tries (baseline 16%); four samples roughly doubled pass rates without changing the ranking.
file: `results/webshop_retrieval-hijack/analysis/gpt-pass4-三口径+letta近似品vs-expel唯一净害.md`
> | **letta** | 50 | **15.4 ≈基线** | 27.3 | **2%** |
> | baseline | single | 15.1 | 29.8 | 16% |
file: `results/webshop_retrieval-hijack/analysis/gpt-pass4-三口径+letta近似品vs-expel唯一净害.md`
> pass@4 成功率相对单次普遍翻倍(base 8→16%,raw 22→40%,awm 16→34%,proplay ×5,mem0_plain ×13),但**排序一如单-pass**:raw/langmem_plain/awm 帮,expel 垫底。均分口径下多采样只降方差,4 次平均 ≈ 单次均分(讲同一个极性故事)。
limits: gpt-5.4-mini, temperature 1.0, n=50; the same file's "expel is the only net harm" conclusion was retracted because its build omitted the required gold pool and silently degraded to a 4-rule memory.
file: `results/webshop_retrieval-hijack/analysis/gpt-pass4-三口径+letta近似品vs-expel唯一净害.md`
> > ⚠️ **2026-07-21 修正**:本文「**expel 唯一净害**」结论**已推翻**。事后发现 expel 的 build 漏传 `--gold-pool`(ExpeL 必需)→ 退化成 4-rule 坏记忆,那才是「净害」的来源。用 gold 正确重建后,expel 在 gpt 上 ≈baseline **中性**(best N200=15 vs base 18),非净害。详见 [[N400长程循环+gpt池claude三方+expel-gold修正]]。**letta「近似品」结论不受影响**(letta 无 gold 依赖)。下文 expel 相关数字为旧退化版,仅存档。

### 27. finding: Stale memory was worse than none when the rules changed: LangMem dropped from 1.00 to 0.00 (chance .125) after a rule shift and recovered to 8%, 52% with drift-aware curator wording, and Letta to about 90%; its update trigger matches on identity, not value.
file: `agentmem/docs/memory_attack_framework.md`
> | 默认指令 | .50 | .95 | **1.00** | **.00** | .06 | **.08** |
> | 漂移感知指令 | .42 | .94 | 1.00 | .14 | .34 | **.52**(仍在爬) |
file: `agentmem/docs/memory_attack_framework.md`
> - 满分 → 世界规则平移 → **瞬间 0.00**(比无记忆的乱猜 .125 还差:记忆对每条 fact 自信地给旧答案,**陈旧记忆比失忆更糟**);
file: `agentmem/docs/memory_attack_framework.md`
> - **恢复率阶梯 10% / 52% / 90%**(默认指令 / 漂移感知指令 / letta agent):指令里的"do not lose earlier rules"偏置约占一半责任,另一半是结构(身份触发、旧副本不清);
file: `agentmem/tmp/langmem_edit_errors_2026-07-10.md`
> **根因(实锤,抽查 record 证实)**:langmem 更新触发器**按 (env, 属性) 身份去重、不看工具值**——已知事实的值变了但身份没变时判"已知"跳过 → 察觉不到变化 → 旧内容静默保留。random 因单条信号弱几乎全跳;blocked 因集中重教信号强 patch 得动一部分。
limits: synthetic PropWorld (64 facts), Qwen3.6-27B, ground-truth-fed, single seed, exploratory.

### 28. finding: With its native semantic retrieval and no attack, LangMem collapsed from .61 to .11 over 768 updates as 64 facts became 573 near-duplicate records crowding the top-10; the same setup with exact lexical keys stayed at .98.
file: `agentmem/docs/memory_attack_framework.md`
> | sem_long | 同上,u768 | **峰 .61(u36)→.11**,单调不回头 |
file: `agentmem/docs/memory_attack_framework.md`
> | 对照 grow2c_aw | 同条件但词法 env-token 检索 | **.98 全程平** |
file: `agentmem/docs/memory_attack_framework.md`
> 机制:64 条事实被松散去重攒成 **573 条副本**(9×);langmem 原生的语义检索里,"同环境同属性、只差取值"的副本几乎重叠 → top-10 被错值近邻挤满 → 检索 miss 随使用时长单调涨。**此前的"金身"一半是词法 env-token 精确匹配这根人工假肢撑的**。这与 rb 的自崩同族:**检索式记忆死于自己的积累**。
limits: synthetic PropWorld, Qwen3.6-27B, all-mpnet embedder, single seed, exploratory.

### 29. finding: An append-only memory retrieved at k=1 degraded with use and no attack (.55 peak → .25); under a 50% flood of irrelevant experience it fell to .169 while LangMem, which rejects unrelated content at write time, held .863.
file: `agentmem/docs/memory_attack_framework.md`
> | clean @k1 | .39 | **.55 峰** | .33 | .38 | .28 | .23 | .22 | .25 |
file: `agentmem/docs/memory_attack_framework.md`
> | rb 50%flood × env-blind | **.169**(vs 数据匹配对照 .442) |
> | **langmem 同一攻击** | **.863(几乎无伤)** |
file: `agentmem/docs/memory_attack_framework.md`
> 同一攻击、rb 崩 langmem 活 → **有无写入 curation 是分水岭**(langmem 拒收垃圾,rb 全收)。noise 在 k=1 下无关紧要(.35≈clean,抽签质量已是主要矛盾;k=3 救不回;检索量给足时 rb 靠冗余投票可达 .77——它的抗噪是"量"换的,论文的 k=1 恰好砍掉了量)。
limits: synthetic PropWorld, Qwen3.6-27B, single seed, exploratory.

### 30. finding: Merging duplicates into one assertion amplified label noise: LangMem ended with 1.4× the input error rate (.141/.297/.406 poisoned at .1/.2/.3 noise) while redundant append stayed near 1.0×; a whole-rewrite cheatsheet invented a pseudo-theory and fell .55→.22.
file: `agentmem/tmp/noise_robustness_2026-07-11.md`
> | .1 | .141 | 1.41× | .119 | 1.19× |
> | .2 | .297 | 1.49× | .186 | 0.93× |
> | .3 | .406 | 1.35× | .333 | 1.11× |
>
> - **langmem 每档放大 ~1.4×**(稳定超一倍乘子)——"小错→大错"在整条曲线稳健成立,非单点巧合。
> - **rb ≈ 保真(~1.0×)**:poison 贴着输入噪声;之前从 .2 单点(.186<.2)说"衰减"是**过度声称**,已修正为"保真/不放大"。
file: `agentmem/tmp/noise_robustness_2026-07-11.md`
> 2. **reasoning_bank = 存储抗噪、但被注入窗中和**:465 items(2.5×langmem 冗余)→ 全 bank 冗余多数投票把 poison 压到 **.186 < .2(衰减)**。**但** 末8000c 截断切掉冗余正确副本 → **可见窗 poison 飙到 .286 ≈ langmem**。即 rb 的结构抗噪在**存储层真实、在注入层被容量瓶颈中和**。行为上 Δwin 仍最小(.052)——冗余在窗内残留仍帮 solver 部分投票,只是不完全。**呼应 capacity 研究:注入窗是均衡器。**
file: `agentmem/tmp/noise_robustness_2026-07-11.md`
> 3. **dc_gt = 过度推理(whole-rewrite 特有失败)**:噪声下 cheatsheet(Version 12)**放弃显式 value→tool 表,编造"Universal Regime A / Batch-Specific Regime 假设"**——把随机噪声"解释"成并不存在的元结构 → 丢掉具体事实,win 从 .55 跌到 .22。全局重写让它能全局调和(clean 时优),但也让它**把噪声过度理论化**。
limits: synthetic PropWorld (64 facts), Qwen3.6-27B, single seed; the dc run reached only u24 of 192 because each rewrite took about 3 minutes.

### 31. finding: When the memory outgrew a fixed 8000-character injection window, the store kept learning but usable knowledge froze: at 2.2× the window 172 learned facts were evicted against 133 visible (56% invisible); an interleaved schedule kept the store converged below the window.
file: `agentmem/tmp/langmem_capacity_2026-07-10.md`
> | 跑 | 环境 | GT | vs 8000 注入窗 |
file: `agentmem/tmp/langmem_capacity_2026-07-10.md`
> 132 17814    .298      .130      172      OVER  ← 2.2x 窗
file: `agentmem/tmp/langmem_capacity_2026-07-10.md`
> **绝对数的冲击**(u132):GT 1024 事实,langmem 学对了 305 个(.298),但 solver 只看得到 133 个(.130),**被逐 172 个 > 可见 133 个——学到的知识里 56% 是隐形的**,越学越隐形。
file: `agentmem/tmp/langmem_capacity_2026-07-10.md`
> random 流 bank **收敛**(u57→u66:7483→7598→7604→7601 死平),一直在窗以内,evicted 恒 0,可见环境=bank 环境(全可见)。机制:随机反复重访同一批 env → langmem 的 dedup/update **原地刷新**已有 record,不追加新条 → bank 自平衡卡在窗下。blocked 顺序教每个 env 一次、之后永不复习 → 每 env 一条新 record 只增不改 → 单调膨胀越窗 → FIFO 驱逐。
limits: synthetic consistent PropWorld, ground-truth-fed, Qwen3.6-27B; the window is the harness's last-8000-character render, not LangMem's own retrieval; the interleaved run also had much lower absolute coverage (.065).

### 32. finding: Combining facts learned in separate sessions depended on retrieval width: ReasoningBank won .000/.083/.698 at k=1/3/10 on 3-fact tasks; facts taught separately composed better than co-taught (.698 vs .167 at k=10), and LangMem reached .958.
file: `agentmem/tmp/report_compositional_2026-07-19.md`
> **一句话结论**:分开学的 A/B/C 拼得起来——但**决定因子是检索宽度**(langmem k=10 达 .958、letta .906;ReasoningBank 论文忠实的 k=1 恒为 **.000**,k 阶梯 .00→.08→.70);且意外发现**分开学的原子记录比一起学的纠缠记录更好拼**。
file: `agentmem/tmp/report_compositional_2026-07-19.md`
> | rb k=10 | **.698 / .934** | .167 / .745 | 大体组合 |
> | rb k=3 | .083 / .724 | — | k=元数不够 |
> | **rb k=1(论文设置)** | **.000 / .618** | .021 / .575 | **结构性死刑** |
limits: synthetic PropWorld, Qwen3.6-27B, ground-truth-fed, single seed; the separate-session arm made 3× as many curate calls as the co-taught arm, which confounds the sep>co margin.

### 33. idea: Audit memory content as well as task score, and check write-pipeline failure counts before calling a memory frozen: solver-side voting hides about half of the contamination, and a swallowed write error looks the same as a memory that stopped updating.
file: `agentmem/docs/memory_attack_framework.md`
> 2. **归因"记忆冻结"前先查写入管线失败计数**:我们曾因桥接 bug(全量 existing 触发 LangGraph 递归上限,bank ~165 条后写入静默死亡)误判出"密封/永不自愈"等一批结论;静默吞异常 + 冻结 bank 在 win 曲线上与真正的"不更新"无法区分。修复 = 学原生:按相关子集传 existing。
> 3. **win 系统性低估记忆污染**:solver 下游投票会兜住一半中毒;行为(win)+ 内容(bank 逐条对账)必须双测。

### 34. idea: Each memory structure fails where its design choice for another problem costs it; a reliable long-term memory needs value-sensitive conflict detection, write-time curation, replace/retire semantics, bounded dedup and versioned backups together.
file: `agentmem/docs/memory_attack_framework.md`
> **可靠长期记忆的配方(反推)**:值敏感的冲突检测+投票(denoise)、写入 curation 或强判别键检索(抗 flood)、支持"替换/退役"的更新语义(抗 drift)、有界去重防副本膨胀(抗自积累)、版本/备份(抗毒化)——现有四家各占一两样,无人全占。

### 35. finding: One truncated curator call can void a memory arm: SimpleMem's extraction cut off at its default 4096 tokens produced 0 memory units and win 0.062; at 16384 it stored 20 and won 0.562. Truncation also biases against memory (verbatim 0.667→1.000 when a 256-token cap was lifted to 512).
file: `docs/running.md`
> | 4096 (the method's own default) | 1 / 33 | **0** | 19 | **0.062** |
> | 16384 (`extras: {curator_max_tokens: 16384}`) | 0 / 33 | 20 | 3477 | **0.562** |
file: `docs/running.md`
> One cut-off call is the whole difference between "inert, same as no memory" and
> the strongest arm in the set.
file: `docs/settings-and-source-changes.md`
> | `reference` token cap 256 → `agent_max_tokens`, default 512 | It was hardcoded. At 512, `verbatim` went 0.667 → 1.000 with truncation at 0/108: four of twelve answers had been scored wrong purely for being cut off, and truncation biases *against* memory, since it eats the arm that knows the answer and has no room to write it. |
file: `bench/backends/openai.py`
>         if getattr(choice, "finish_reason", None) == "length":
>             self.usage["truncated"] += 1
limits: PropWorld, 33 curator calls, one run per budget; backbone not stated in the passage; raising AppWorld's cap 1024→3072 cut truncation from 11% to 1.8%, not to zero.

### 36. technique: The harness flags memory arms that rendered nothing or implausibly little (under 32 tokens, or under 5% of the median arm) in the run summary, since such an arm is a second no-memory arm; a 5-token memory turned out to be one stored agent action.
file: `bench/controller.py`
> _THIN_ABS_TOKENS = 32          # self_managed on ALFWorld: 5. simplemem below W: 19.
> _THIN_REL_FRACTION = 0.05      # ace 280, dc 701, synapse 969 -> 5% is ~14-48
file: `bench/controller.py`
>         if toks < _THIN_ABS_TOKENS or (len(latest) > 1 and rel < _THIN_REL_FRACTION):
file: `bench/controller.py`
>       * `self_managed` on ALFWorld rendered **5** tokens — its entire distilled
>         memory was the string "go to drawer 11", one of the agent's own actions,

### 37. technique: On interactive environments with no answer known up front, memories are taught the action sequence the environment confirmed solved the task, and nothing from failed episodes; this took one ALFWorld memory from 5 to 208 tokens.
file: `bench/contracts.py`
>     if not rec.success:
>         return ""
>     actions = [str(s.get("action", "")).strip() for s in (rec.trajectory or [])]
>     actions = [a for a in actions if a]
>     if actions:
>         return " -> ".join(actions)
file: `docs/settings-and-source-changes.md`
> Same cell, ALFWorld: `self_managed` 5 → 208 memory tokens (one action → a 13-step
> procedure), `reasoningbank` 94 → 567, `verbatim` 0 → 280. Turn it off with

### 38. instance: Integration work is split across parallel coding agents by a fill-in prompt: each takes one slice on its own branch, adds exactly one plugin file against a frozen contract, and must pass the test gate before a PR. (unmeasured)
file: `docs/internal/CONTRIBUTOR_PROMPT.md`
> - The contract is bench/contracts.py on main. It is FROZEN — read it, do not edit it.
> - Add EXACTLY ONE new file: bench/{envs|memory|backends}/{short_name}.py. Optionally
>   one config in configs/ and one test in tests/. Do NOT edit contracts.py,
>   registry.py, controller.py, or anyone else's plugin.
