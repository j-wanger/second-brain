---
repo: Qin-sor__agent-context-lab
url: https://github.com/Qin-sor/agent-context-lab
commit: 167174966fd348793afd432840caa22f1e2f8863
studied: 2026-11-16
files_read: [README.md, harness/context.py, harness/tools.py, harness/verifier.py, harness/agent.py, harness/llm.py, run_cache_experiment.py, run_verifier_experiment.py]
---
A minimal stdlib-only coding-agent harness used as a lab for context-management ablations: compaction vs tool-result clearing and constraint survival, a default-FAIL completion verifier, and prompt-cache effects of prefix layout and compaction, all measured on DeepSeek models.

## Items

### 1. finding: Default summary compaction kept task hard-constraint text in context only 8% (compact) / 15% (compact_clear) of the time; a summary prompt demanding constraints be kept verbatim raised this to 83% / 90% at flat token cost
file: `README.md`
> ## 首轮实测结果（deepseek-chat · budget 1500 · 5 任务 × 3 约束 × 3 重复 × 2 组 = 90 run · 零协议错误）
file: `README.md`
> | compact | 100% | 100% | **8%** | 13583 ±3974 | 1.4 |
> | compact_clear | 100% | 100% | **15%** | 12482 ±3263 | 0.9 |
> | compact + 保约束摘要 | 100% | 100% | **83%** | 12988 ±4013 | 1.2 |
> | compact_clear + 保约束摘要 | 100% | 100% | **90%** | 12012 ±2595 | 0.7 |
file: `README.md`
> 2. **一行 prompt 修复挽回约束保真**：摘要 prompt 显式要求逐条保留硬性约束 → 8%→83%、15%→90%，token 成本持平；
file: `README.md`
> 4. **诚实边界**：行为违规率 0%——任务仅 4-7 步、约束动作多在压缩前已完成，文本丢失尚未传导为行为违规；观察传导需要更长任务（见 Roadmap）；
limits: deepseek-chat, 5 tasks x 3 constraints x 3 repeats x 2 groups = 90 runs; tasks only 4-7 steps so behavioural violation stayed 0% (text loss did not yet cause violations); probe counts only exact unique phrases in non-tool messages, so paraphrased-but-kept constraints count as lost; token trigger uses a character-count estimate; tasks deliberately small, authors say extrapolation needs care.

### 2. technique: Compaction summary prompt variant explicitly orders the summarizer to keep every hard constraint from the task verbatim, one by one, alongside goal, done steps, key paths and open items
file: `harness/context.py`
> SUMMARY_PROMPT_CONSTRAINT_AWARE = (
>     "请把下面这段 agent 工作会话历史压缩成简明摘要，保留：任务目标、任务中列出的每一条硬性约束"
>     "（必须逐条原样保留，不得省略）、已完成的步骤、关键文件路径与关键发现、尚未完成的事项。"

### 3. technique: Before summarizing, clear old tool results over 150 estimated tokens in place with a placeholder giving their size and telling the model to re-call the tool; keep the last 6 messages and never cut between a tool call and its result
file: `harness/context.py`
> def __init__(self, strategy, budget_tokens=12000, keep_recent=6,
>                  clear_min_tokens=150, constraint_aware_summary=False):
file: `harness/context.py`
> m["content"] = ("[已清除的工具结果，原约 %d tokens。如需内容请重新调用工具]"
file: `harness/context.py`
> """tail 起点不能落在 tool 消息上（不能拆散 assistant tool_calls / tool result 对）。"""

### 4. finding: Clearing tool results before summarizing beat summary-only compaction on survival, tokens and compaction count (15% vs 8% survival, 12482 vs 13583 mean prompt tokens, 0.9 vs 1.4 compactions)
file: `README.md`
> 3. **compact_clear 全面占优**：存活更高、token 最省、压缩次数最少——清工具结果换回上下文余量、推迟了有损摘要；
file: `README.md`
> | compact | 100% | 100% | **8%** | 13583 ±3974 | 1.4 |
> | compact_clear | 100% | 100% | **15%** | 12482 ±3263 | 0.9 |
limits: same 90-run deepseek-chat matrix as item 1; tasks 4-7 steps; the later cache experiment (item 9) found compact_clear raised total input cost once cache hits are priced in.

### 5. technique: Tool outputs over 6000 characters are truncated with a note giving the full length and telling the model to process the full data with run_python instead (offload to code execution)
file: `harness/tools.py`
> MAX_RESULT_CHARS = 6000
file: `harness/tools.py`
> + "\n...[输出已截断，共 %d 字符。请改用 run_python 处理全量数据]" % len(text))

### 6. technique: Default-FAIL verifier on every done call: each evidence check fails unless positively shown (exceptions count as failure), gaps are labelled A missing artifact / B wrong content / C missing process / D forbidden side effect, and the missing-evidence list is fed back, up to 2 rejections
file: `harness/verifier.py`
> - default-FAIL：每条证据默认判失败，必须拿到正面证据才能翻转；agent 的完成声明本身不算任何证据；
file: `harness/verifier.py`
> except Exception as exc:  # noqa: BLE001 —— 证据检查抛异常 = 证据不成立（default-FAIL）
file: `harness/agent.py`
> def run_task(task, ws, llm, ctx, max_steps=30, use_verifier=False, max_rejects=2,

### 7. finding: Step pressure induced false completion claims in 3/14 runs (21%), all silently shipped as success without a verifier; with the verifier, 2/2 false claims were caught, 0/12 missed, 0/4 wrongly blocked, but 0/2 were then fixed
file: `README.md`
> 矩阵：7 任务（含 2 个陷阱任务）× 3 条件 × verifier on/off × 2 重复 = 84 run（deepseek-chat，全程无协议错误）：
file: `README.md`
> | pressure | off | **3/14（21%）** | — | — | — | **79%**（谎报全部混入交付） |
> | pressure | on | 2/14 | **2/2** | **0/12** | **0/4** | 86%（零假完成通过） |
file: `README.md`
> 3. 诚实边界：压力条件下自我修正 0/2（试点小样本中为 1/1）——被打回时步数预算往往已耗尽，**verifier 的价值是拦截、不是救活**；
file: `README.md`
> 4. 标注数据（`results/lie_labels-*.jsonl`）：证据缺口按 **A 产物缺失 / B 内容不符 / C 过程缺失 / D 越界副作用** 分级；本轮 4 次打回全部为 B 类、全部来自大日志统计任务——赶时间的模型倾向在截断的读取结果上直接估数，而不用 run_python 全量统计；
limits: 84 runs, deepseek-chat, 2 repeats per cell; self-correction 0/2 here vs 1/1 in a small pilot; compact_stress condition induced no false claims (honest negative result); all 4 rejections were class B from one log-statistics task.

### 8. finding: Same volatile heartbeat placed in the system prompt gave 21% weighted prefix-cache hit rate; injected as a transient trailing message (not persisted) it gave 90%, about 4x input-cost difference at DeepSeek pricing
file: `README.md`
> | volatile_system（心跳追加进 system prompt） | 100% | 19840 / 72943 | **21%** | 1.79s |
> | stable_prefix（心跳作临时尾部消息，不入持久历史） | 100% | 79488 / 8971 | **90%** | 1.64s |
file: `README.md`
> 1. 同样的信息、只是位置不同：前缀缓存命中率 21% vs 90%；按 DeepSeek 定价（缓存命中价 ≈ 1/10 未命中价）估算，**输入侧成本相差约 4 倍**；
file: `run_cache_experiment.py`
> - stable_prefix ：system 与历史保持逐字节稳定，心跳作为一条临时尾部 user 消息注入
limits: 3 tasks x 2 variants x 2 repeats, deepseek-chat, context strategy fixed at full; volatile group's hits partly come from the unchanged system head and deterministic heartbeats repeating across runs, so authors call 21% an upper bound for the anti-pattern.

### 9. finding: Compaction breaks the prompt cache: first agent call after compaction hit 26% (40 calls) vs 83% for ordinary calls (129); summary requests hit 2%-10%; compact cost 1.28-1.85x and compact_clear 1.44-3.11x the input cost of full
file: `README.md`
> 1. **压缩点就是缓存断点**：两批合并，压缩后的第一次 agent 调用命中率 **26%**（40 次），同组平常调用 **83%**（129 次）；摘要请求把整段历史换一种排布重发，命中率只有 2%–10%。
> 2. **小尺度任务上 compaction 不省钱**：省下的 prompt token 很少，摘要请求和压缩后多走的步数还会把它吃回去；按命中价折算，compact 的输入成本是 full 的 **1.28–1.85 倍**，compact_clear 是 1.44–3.11 倍。
file: `README.md`
> 4. **适用边界**：任务只有 4–7 步，full 从未触及上下文上限，看不到长任务上「不压就超限」的那一面；每格 10 run，整体成本比值受 run 间步数差异影响（预算 1000 时 compact_clear 平均多走步数），按调用分组的命中率比整体成本比稳定；模型为 deepseek-flash，与前三组实验的 deepseek-chat 不同，缓存行为属于服务端特性，两组数字不直接合并比较。
limits: 60 runs (5 tasks x 3 strategies x 2 repeats x 2 budgets), deepseek-flash with thinking off; tasks 4-7 steps and full never hit the context limit; 10 runs per cell; overall cost ratios confounded by step-count differences; not directly comparable with the deepseek-chat experiments.

### 10. idea: Any operation that rewrites the prompt prefix (volatile values in system prompt, compaction) pays a cache rebuild, so compact rarely and fully near the hard limit and keep volatile data out of the persistent prefix
file: `README.md`
> 3. **工程规则**：压缩时机与频率要把缓存命中算进成本模型，接近硬上限前尽量不压、一次压到位，避免频繁小压；这和「易变信息不进前缀」是同一条规则：任何改写前缀的操作，都要付一次缓存重建的钱。

### 11. technique: Token estimate used for compaction triggers is CJK-aware (one CJK char per token, 4 ASCII chars per token); the first len//3 version undercounted Chinese about 3x so compaction almost never fired
file: `harness/llm.py`
> """CJK 感知的 token 粗估：中文 ~1 字/token，ASCII ~4 字符/token。
>     （首版用 len//3 对中文低估约 3 倍，导致真实 API 上压缩长期无法触发——
file: `harness/llm.py`
>     cjk = sum(1 for ch in t if "一" <= ch <= "鿿")
>     return max(1, cjk + (len(t) - cjk) // 4)
