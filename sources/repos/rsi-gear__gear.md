---
repo: rsi-gear__gear
url: https://github.com/rsi-gear/gear
commit: 11bad082e1163d12caf2f955125d596f40b395f1
studied: 2026-11-16
files_read: [README.md, docs/marketing-token-cost.md, docs/guide/en/results.md, docs/guide/en/example-harness.md, docs/guide/en/example-algorithm.md, docs/guide/en/configuration.md, docs/seed-outcome-experience-memory-design.md, docs/dsh-meta-context-offloading-spec.zh-CN.md, skills/refine/SKILL.md, python/gear/algorithms/experience.py, python/gear/algorithms/gepa/algorithm.py, python/gear/algorithms/modification_use.py]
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
