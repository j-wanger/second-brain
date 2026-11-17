---
repo: rsi-gear__gear
url: https://github.com/rsi-gear/gear
commit: 11bad082e1163d12caf2f955125d596f40b395f1
studied: 2026-11-16
files_read: [README.md, docs/marketing-token-cost.md, docs/guide/en/results.md, docs/guide/en/example-harness.md, docs/guide/en/example-algorithm.md, docs/guide/en/configuration.md, docs/seed-outcome-experience-memory-design.md, docs/dsh-meta-context-offloading-spec.zh-CN.md, skills/refine/SKILL.md, python/gear/algorithms/experience.py, python/gear/algorithms/gepa/algorithm.py, python/gear/algorithms/modification_use.py, docs/vision.md, docs/dsh-self-evolving-harness-spec.md, docs/partial-evidence-promotion-experiment-plan.md, docs/harness-agnostic-refine-skill.md, docs/trajectory-replays.md, docs/guide/en/meta-agents.md, docs/guide/en/target-harness.md, docs/guide/en/evolutions.md, skills/refine/references/protocol.md, skills/refine/references/target-harness-editing.md, docs/champion-gepa-parent-sampling.zh-CN.md, examples/automationbench-marketing/harness/workflows/resolve-workflow-sources.md, examples/automationbench-marketing/harness/workflows/source-backed-operations.md, docs/validation/unattended-software-2026-10-15.md, docs/codex-meta-runner.zh-CN.md, docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md]
deepened: 2026-11-16
---
Gear is a harness-evolution framework: a Meta agent reads task trajectories and evaluation feedback, proposes edits to a target agent's prompts, tools, skills and context management, and a runtime evaluates, ranks and promotes candidates under frozen budgets and a held-out gate.

## Items

### 1. finding: Same model and effort, Gear-optimized DSH harness vs base: GPT 5.6 Luna medium Marketing pass 27.0% to 40.0%, Support 17.0% to 25.0%, Terminal-Bench 52.8% to 62.9%; GPT 6 Astra max Codex vs DSH+Gear 57.0% to 61.0% Marketing, 86.7% to 87.6% Terminal-Bench.
file: `README.md`
> | GPT 5.6 Luna (medium) | DSH (Base) | 27.0% | 75.4% | 17.0% | 72.9% | 52.8% |
> | GPT 5.6 Luna (medium) | DSH + Gear | **40.0%** | **83.9%** | **25.0%** | **81.3%** | **62.9%** |
> | Δ (percentage points) | | +13.0 | +8.5 | +8.0 | +8.4 | +10.1 |
> | GPT 6 Astra (max) | Codex | 57.0% | 84.1% | 35.0% | 88.4% | 86.7% |
> | GPT 6 Astra (max) | DSH + Gear | **61.0%** | **86.3%** | **39.0%** | **88.7%** | **87.6%** |
limits: README gives no task counts, seeds or held-out split for this table; the documented Marketing experiment (item 2) optimized on the same public tasks and reached 36%, not 40%, so the 40% figure's provenance is not shown in the files read; the docs state the case "makes no independent generalization or official SOTA claim".

### 2. finding: Five Meta rounds on 100 public AutomationBench Marketing tasks raised Luna medium's strict pass rate 27% to 36% and objective completion 75.37% to 81.19%; round 5 fell to 34/100 and was rejected.
file: `docs/guide/en/example-harness.md`
> Target model, medium effort, public task set and evaluation contract were fixed during the five rounds. The original and final full-set pass rates were 27% and 36%, a 9-point observed gain. Objective completion moved from about 75.37% to 81.19%.
file: `docs/guide/en/example-harness.md`
> | 5 | 34/100 | 36/100 | Record-set and payload consistency helpers; strict success fell, so this change was rejected. |
file: `docs/guide/en/example-harness.md`
> Official model points appear on the same chart with `*`; their task scope and completion definition differ from this local experiment. These public tasks were used for optimization, so this case makes no independent generalization or official SOTA claim. See [scoring and comparability](results.md).
limits: single run on the optimization set itself (no held-out); a pinned historical version, not the current Python implementation; round 2 originally accepted at 33/99; the later 50/100 at max effort is a separate evaluation with no extra Meta round and must not be attributed to a harness change.

### 3. finding: With the same optimized harness on 100 Marketing tasks, Luna max averaged $0.0568 per task vs $1.1858 for Astra max, despite using 1,230,874.82 vs 450,295.58 total tokens per task.
file: `docs/marketing-token-cost.md`
> | **Total tokens** | **1,230,874.82** | **450,295.58** |
> | **Estimated API cost (USD)** | **$0.0568** | **$1.1858** |
file: `docs/marketing-token-cost.md`
> Averages cover 100 valid task runs per model, including recorded subagent usage. Costs use standard API prices as of September 18, 2026: [Luna](https://developers.openai.com/api/docs/models/gpt-5.6-luna) $0.20/$0.02/$1.20 and [Astra](https://developers.openai.com/api/docs/models/gpt-6-astra) $10/$1/$50 per million uncached input/cached input/output tokens. These are API-equivalent estimates for runs made through Codex subscriptions, not actual bills. They exclude harness optimization, historical invalid attempts, session-title generation, and infrastructure costs.
limits: 100 valid task runs per model; API-equivalent estimates from list prices, not bills; exclude harness optimization, invalid attempts and infrastructure; Luna max pass rate 53% vs Astra 57% per README.

### 4. technique: Meta's experience memory: one immutable record per candidate paired against its actual parent; before each diagnosis at most 3 cards (direct parent first, then records matching current failed tasks x6 and semantic targets x5), each 2048 bytes, 12 KiB total.
file: `python/gear/algorithms/experience.py`
> MAX_CARD_BYTES = 2048
> MAX_CONTEXT_BYTES = 12 * 1024
file: `python/gear/algorithms/experience.py`
>     cards = [card(direct, ["actual direct parent edit outcome"])] if direct else []
file: `python/gear/algorithms/experience.py`
>         score = len(matches) * 6 + len(targets) * 5
file: `python/gear/algorithms/experience.py`
>     )[: 3 - len(cards)]:
>         cards.append(card(record, reasons))

### 5. idea: Keep raw experiment records as the source of truth and derive bounded, queryable experience cards from them, rather than have the meta agent repeatedly maintain a global MEMORY.md; keep meta experience out of the target harness.
file: `docs/seed-outcome-experience-memory-design.md`
> 不建议让 Meta 反复维护一个全局 `MEMORY.md`，也不需要在第一版引入向量数据库。
file: `docs/seed-outcome-experience-memory-design.md`
> 这里的 experience 服务于 **Meta 怎样改 harness**。Target 使用的 `harness/skills/` 属于另一种产物。不能把所有 Meta 经验直接写进 Target，否则会改变被评测的 harness、增加运行时上下文，并混淆经验检索与技能演化。

### 6. idea: Negative experience needs separate execution and effect axes: a discarded or unpromoted candidate is not evidence its change failed, and an infrastructure failure must never be recorded as reward 0.
file: `docs/seed-outcome-experience-memory-design.md`
> `discarded / not selected / not promoted` 不能直接映射为负经验。候选可能有效，只是另一个候选更优。基础设施异常也不能记为 reward=0，更不能总结成某个修复机制无效。

### 7. technique: Before crediting a harness edit, check from native session logs whether the changed resource was actually read or injected (observed, attempted-failure, not-observed, unknown); missing or partial logs never establish absence.
file: `python/gear/algorithms/modification_use.py`
> STATUSES = ("observed", "attempted-failure", "not-observed", "unknown")
file: `docs/guide/en/results.md`
> `gear experience read RUN_ID REF --snapshot DIGEST --view modification-use` pages through changed-resource observations for candidate trials. Python sync/async `experience_read` accepts the same view. Cards contain status counts and `task-results` contains per-task summaries. The four statuses are `observed` (exact content read or injected), `attempted-failure` (a matching read failed), `not-observed` (a supported Skill was absent from complete listed sources), and `unknown` (insufficient evidence). Missing logs, unsupported code execution, mismatched content and removed files never establish absence.

### 8. technique: Staged candidate promotion (GEPA default widths 2 then 1): candidates are ranked on a small local task scope, up to two go to a 40% bridge scope, one to the full seed set; 170 new executions per 4-candidate batch at 100 tasks.
file: `python/gear/algorithms/gepa/algorithm.py`
>         promotion_widths: tuple[int, ...] = (2, 1),
file: `docs/guide/en/example-algorithm.md`
> | 100 | 15 | 40 | `4 × 15 + 2 × (40 − 15) + (100 − 40) = 170` |

### 9. instance: Held-out task IDs are withheld from the search algorithm and the Meta agent and are checked only by the final acceptance gate (unmeasured).
file: `docs/guide/en/configuration.md`
> Terms allow negative penalty weights and require positive scales. Constraints support `minimum` and `no_regression` against `initial_baseline`, with optional nonnegative tolerance. Thresholds follow each metric's maximize/minimize direction. Task protection additionally supports `no_new_violation` for positive boolean/equality predicates: a task passed by the baseline must remain passed. Protected tasks must belong to their declared partition. Held-out protection is checked only by the final gate; its task IDs are absent from algorithm and Meta inputs.

### 10. idea: Switching to a fresh session does not by itself shrink context; the saving comes from keeping full history in storage and loading only what recovery needs, at the cost of session rebinding and possible prompt-cache loss.
file: `docs/dsh-meta-context-offloading-spec.zh-CN.md`
> 换 session 本身不会减少上下文，减少来自“完整历史留在存储，下一次请求只加载恢复所需内容”。如果只需要缩短请求，同 session compaction 是改动更小的方案。本提议选择 fresh session，是为了显式记录每次交接和执行连续性；代价是要处理 session 绑定迁移、局部运行时重建，以及可能的 prompt cache 损失。

### 11. instance: Meta-managed harness evolution keeps the Meta harness fixed and separate from the target: the control plane never runs a candidate, and the authoritative diff is computed from the git worktree, never taken from the model's own file list or diff. (unmeasured)
file: `docs/dsh-self-evolving-harness-spec.md`
> Gear V1 是 **meta-managed harness evolution**：固定 MetaHarness 负责诊断和写代码，TargetHarness 是演进对象。Meta 不修改自己当前使用的 harness，也不在 Control Plane 激活 target candidate。
file: `docs/dsh-self-evolving-harness-spec.md`
> `finalize_candidate` 开始 seal：停止接收新修改并等待在途操作完成。Gear 随后从 Git worktree计算 authoritative diff和 patch digest，模型提交的文件列表或 diff从不作为权威输入。seal 后任何修改都会使验证失败。
file: `docs/dsh-self-evolving-harness-spec.md`
> - candidate 不可改变 DSH base、依赖/lockfile、compiler/toolchain、模型/provider、sandbox、Hitch、Harbor verifier 或 promotion policy。
> - baseline/candidate 只有 harness ref 不同；dataset、模型、参数、attempt、timeout、sandbox 和评分公式保持 parity。

### 12. idea: When some rollouts fail for infrastructure reasons, compare baseline and candidate only on the intersection of cells valid on both sides, use those paired aggregates for every promotion input, and still fail closed on identity mismatch or an empty pairing.
file: `docs/partial-evidence-promotion-experiment-plan.md`
> invalid observation 是缺失证据，不是零分，也不是整轮失败。只要 baseline 和 candidate 仍有至少一个共同有效的 rollout cell，就在有效配对交集上继续 selection 和 promotion；未配对 cell 只进入审计记录。
file: `docs/partial-evidence-promotion-experiment-plan.md`
> Candidate metrics 和默认质量排序使用 paired candidate projection，而不是 candidate 自己全部 valid trials 的非配对 aggregate，避免不同 candidate 因有效子集不同而不可比。
file: `docs/partial-evidence-promotion-experiment-plan.md`
> `requiredTaskIds` 必须直接从 `PairedTrial[]` 按 task 聚合。不能分别从 baseline/candidate 的全部 valid repetitions 聚合，否则双方在不同 repetition 上各自 valid、但实际没有共同 cell 时会产生虚假证据。

### 13. idea: A Meta agent's "I diagnosed this run" must rest on evidence actually read: opening the first page of a trajectory proved nothing, so diagnosis receipts require a reconstructed failure bundle, and failed evidence gates return the next tool call to make rather than an error string.
file: `docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md`
> 当前只要 Meta 查询某个 run 的 `offset=0`，Gear 就把该 run 记入 `diagnosedRunRefs`。这只能证明访问过首页，不能证明读取了有效轨迹或 verifier evidence。
file: `docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md`
> 8. 只有成功读取 failure bundle 才能形成 diagnosis receipt；
> 9. 所有可恢复的 evidence gate 失败都返回明确的下一步工具调用；
> 10. Meta 在正式提交前可以主动查询 finalization readiness。
file: `docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md`
> 这会让 Meta 在接近时限时反复提交、手工映射 run ID，甚至已经补查最后一个 run 后仍来不及再次提交。

### 14. idea: Raw event paging is the wrong view of a trajectory for a diagnosing agent: one run held 103,479 events of which 103,321 were streaming chunks (about 1,035 pages); rebuild the effective context surface and turn/step/tool pairs instead.
file: `docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md`
> 默认 limit 为 20，上限为 100。一个包含 103,479 条事件的 run 需要约 1,035 页，其中 103,321 条是 `assistant/chunk`。
file: `docs/meta-trajectory-reconstruction-and-verifier-evidence-implementation-plan.md`
> 1. Meta 一次查询即可看到一个失败 run 的 task、reward、verifier、关键步骤和 final answer；
> 2. 默认结果不包含 `assistant/chunk`；
> 3. Gear 能重建某次 LLM request 当时真正生效的消息 surface 和 request header；

### 15. idea: A harness-edit proposal should name the causal gap, the editable mechanism, and the observations that could disprove it; separate a missing check, a check of the wrong property, lost context, an ineffective procedure and an environment failure, and teach reusable behaviour, not answers.
file: `skills/refine/references/target-harness-editing.md`
> Trace a failure through the task instruction, Target decision, tool result and
> verification. Distinguish a missing check, a check of the wrong property, lost
> context, an ineffective procedure and an environment failure. A truncated
> report is not evidence that the Target saw truncated content. Use the available
> seed evidence before attributing a failure to the harness.
file: `skills/refine/references/target-harness-editing.md`
> A proposed intervention should explain the causal gap, the editable mechanism
> that addresses it, and the observations that could disprove the hypothesis.
> Choose reusable behavior rather than embedding benchmark answers. Environment
> or scorer failures require repair; they are not a reason to teach the Target
> to evade evaluation.
file: `skills/refine/references/target-harness-editing.md`
> Directory membership alone does not mean a resource is active. A DSH prompt
> asset needs a loaded plugin; a workflow file needs an explicit connection.

### 16. instance: The evolved target harness's workflow guidance compiles a source-backed contract and per-record action ledger before the first write, reconciles each payload in both directions, and verifies at the destination by readback, since an API success proves only what it returns. (unmeasured)
file: `examples/automationbench-marketing/harness/workflows/source-backed-operations.md`
> Before the first mutation, write a compact contract from the user request and
> the retrieved sources. Attach a source reference to rules that affect action.
file: `examples/automationbench-marketing/harness/workflows/source-backed-operations.md`
> Verify the contract at the actual destination using returned fields or a
> focused readback: record identity, stored values, recipients, required content,
> and completed status. A successful API response proves only what it returns.
file: `examples/automationbench-marketing/harness/workflows/source-backed-operations.md`
> Reconcile instructions by authority, applicability, effective date, and explicit
> supersession. A newer message does not automatically override the controlling
> procedure or user constraints.

### 17. instance: A source-discovery procedure for agents keeps a compact dependency record (need, source, fact, unresolved question, next read), picks the next read from the unresolved question, moves to another store after a narrow and a broad query add nothing, and never treats endpoint search as proof of absence. (unmeasured)
file: `examples/automationbench-marketing/harness/workflows/resolve-workflow-sources.md`
> `need | source ref and role | fact established | unresolved question | next read`
file: `examples/automationbench-marketing/harness/workflows/resolve-workflow-sources.md`
> Discover an endpoint schema once, then use its app-content search/read operation.
> Record which operation actually ran and whether it returned content, metadata,
> an empty result, or an error. Endpoint search cannot establish that a policy or
> queue is absent.
file: `examples/automationbench-marketing/harness/workflows/resolve-workflow-sources.md`
> Do not exhaust synonyms in one store while another likely store remains
> unchecked. After a narrow query and a broader query add no relevant evidence,
> advance to the indicated history/listing or another available source.
file: `docs/trajectory-replays.md`
> The landing-page replay includes one GEAR workflow-guidance callout. It paraphrases the operational workflow actually loaded in that run: establish governing sources before acting. The 3% threshold comes from the VP Marketing email, not from the harness. This illustrates a correspondence between guidance and behavior, not an isolated causal effect.

### 18. instance: Parent selection for the next candidate mixes exploitation and exploration: with probability p (default 0.5) start from the champion, otherwise sample from the archive's GEPA weights, drawn independently per candidate slot with a deterministic, resume-stable PRNG. (unmeasured)
file: `docs/champion-gepa-parent-sampling.zh-CN.md`
> P(c) = p × 1[c = h] + (1-p) × q(c)
file: `docs/champion-gepa-parent-sampling.zh-CN.md`
> 新增显式策略 `search.parentSampling: epsilon-greedy-gepa-v1`，`search.championProbability` 默认为 `0.5`，允许 `[0,1]` 内的有限数值。其探索分支沿用归档的 GEPA 权重，**不是在全部版本中均匀抽样**。
file: `docs/champion-gepa-parent-sampling.zh-CN.md`
> 每个槽位保存 `selectionBranch`、scope、父代 snapshot、draw index。PRNG 仍为版本化确定性哈希计数器；seed、round ID 和归档摘要固定后，恢复不能重抽。

### 19. instance: The Meta coding agent runs with an ephemeral, config-free home, ignores user config and rules, does not auto-load the candidate's AGENTS file as instructions, sees only the candidate copy and seed feedback, and relies on OS sandboxing rather than prompt restrictions. (unmeasured)
file: `docs/codex-meta-runner.zh-CN.md`
> - 每次使用独立 CODEX_HOME、`--ephemeral`、`--ignore-user-config`、`--ignore-rules` 和
>   输出 JSON Schema；关闭自动读取候选 AGENTS 作为项目指令，候选规则通过任务数据阅读。
file: `docs/codex-meta-runner.zh-CN.md`
> - worker 只向 Codex 挂载候选副本、指定 seed 任务与反馈、必要系统运行库和临时目录。
>   完整项目、原候选目录、其他 operation 日志及 held-out 数据不在读取范围内。
file: `docs/codex-meta-runner.zh-CN.md`
> - 整个 Codex 进程及其工具在平台 sandbox 中执行。Codex 内层 sandbox 使用外部隔离模式，
>   不依赖提示词限制文件读取；平台不支持时执行失败。当前面向 macOS/Linux。应用连接和插件功能在 Meta 子进程中关闭；生成仅使用本次操作给出的素材和工具。

### 20. instance: Agent operations are made recoverable without double-spend: request IDs are admission idempotency keys, an unknown outcome is never treated as unsubmitted or re-sent, and token totals stay null when any turn is incomplete; no hard budget is claimed when calls cannot be pre-reserved. (unmeasured)
file: `docs/guide/en/evolutions.md`
> `resume` recovers the original run, inspecting existing submissions first and
> reusing saved decisions. An unknown submission outcome is not an unsubmitted operation.
file: `docs/codex-meta-runner.zh-CN.md`
> token 统计来自 Codex `turn.completed` 事件，按完整轮次汇总。任一轮缺失的分项保持
> `null`；进程中断、轮次未完成、失败或统计矛盾时不把已完成部分当作总消耗。
file: `docs/codex-meta-runner.zh-CN.md`
> 原生 Codex CLI 尚不能由此 runner 在所有工具、重试和嵌套模型调用前统一预留请求/token
> 额度，因此能力声明 `generationBudget: false`，不支持 `generation` 硬限额。选择该配置时
> 在提交前明确拒绝，不把事后事件计数当作硬限制；美元硬预算也不支持。
