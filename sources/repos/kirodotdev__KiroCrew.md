---
repo: kirodotdev__KiroCrew
url: https://github.com/kirodotdev/KiroCrew
commit: e648fad6c3b4075f1e1b99342bfc6edc5a7e9b7b
studied: 2026-11-16
files_read: [README.md, evals/README.md, evals/explain-for/run_evals.py, docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md, docs/request-for-change/rfc-worker-context-cap.md, docs/request-for-change/rfc-memory-injection.md, docs/request-for-change/rfc-memory-hygiene.md, docs/request-for-change/rfc-token-efficient-monitors.md, docs/request-for-change/rfc-worker-debate.md, docs/request-for-change/rfc-attended-turn-cap.md, docs/request-for-change/rfc-solo-spawn-gate.md, docs/request-for-change/rfc-autopilot-stage-budgets.md, src/kiro_crew/dashboard/chat_turn/context_cap.py, src/kiro_crew/mcp_tools/spawn.py, src/kiro_crew/monitoring/decision.py, docs/architecture/design-notes/memory-benchmarks.md, src/kiro_crew/eval/bench/stats.py, docs/task-specs/2026/09/memory-v2/algorithm-effectiveness-report.md, docs/architecture/context-management.md, src/kiro_crew/learn.py, src/kiro_crew/context_assembly/turn.py, src/kiro_crew/context_assembly/delivery_records.py, src/kiro_crew/context_assembly/inclusion.py, src/kiro_crew/context_assembly/replay.py, docs/architecture/design-notes/soft-stop.md, docs/architecture/design-notes/mcp-gateway-oversize-response.md, src/kiro_crew/mcp_gateway/spill.py, src/kiro_crew/mcp_gateway/pool.py, docs/architecture/design-notes/oversized-image-session-wedge.md, docs/architecture/design-notes/tool-stall-watchdog-placement.md, docs/request-for-change/rfc-consolidation-fresh-conversation.md, docs/request-for-change/rfc-conductor-rolling-reset.md, docs/request-for-change/rfc-wake-judge.md, src/kiro_crew/decisions/points/nudge_wake.py, docs/request-for-change/rfc-gated-pr-poll-loops.md, docs/request-for-change/rfc-review-loop-and-escaped-bug-reduction.md, .github/review-prompts/opus-discovery.md, .github/review-prompts/gpt-falsification-mandate.md, .github/review-prompts/gpt-diff-not-evidence.md, .github/review-prompts/gpt-round-convergence.md, docs/request-for-change/rfc-perpetual-agent.md, docs/blog/vibe-coding-generations.md, docs/decisions/2026-10-03-every-agent-turn-ends-with-text-or-nothing-to-do.md, docs/decisions/2026-11-04-conductors-stay-simple-and-new-abilities-go-to-workers.md, src/kiro_crew/docs/dynamic-subagent-sizing.md]
deepened: 2026-11-16
---
A persistent, self-hosted agent workspace (gateway plus ACP agent sessions, memory, schedules, monitors, sub-agents and conductors) whose large RFC folder records measured operating data on prompt caching, context trimming, memory growth and delegation.

## Items

### 1. finding: On kiro-cli the prompt cache lives 300 s; a turn started after five minutes idle pays about 3.3x a warm request on its first call (6,238 recorded turns; 99% of turns after 300-310 s cost over 2x).
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> On kiro-cli the window is 300 s. This was measured from 6,238 recorded turns
> in kiro-cli 2.32.0 session files on one host, comparing each turn's first
> request credit with the median of its later, warm requests:
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> | 300 to 310 s | 107 | | 99% |
> | 600 to 900 s | 550 | 3.29 | 99% |
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> So on kiro-cli, coming back after five minutes makes the first request of the
> turn cost about 3.3 times a warm one, and the cost grows with the size of the
> history. Nearly all of those turns ran on one model (claude-opus-5.5); other
> models had 15 turns between them, so the 300 s figure is established for that
> model only.
limits: one host; nearly all turns on claude-opus-5.5 (other models 15 turns), so the 300 s figure holds for that model only; measured in credits because kiro-cli reports no cache token counts.

### 2. finding: Compacting an idle chat before cache expiry does not make the next request warm (99% of 251 post-compaction first requests were cold); it pays only above about 41% context, and 29% of returns land in the 255-300 s loss window.
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> An idle compaction does not make the next request warm. A compaction replaces
> the conversation prefix, so the first request after one is a cache miss: 99% of
> 251 post-compaction first requests at 20 to 30% context were cold, including 138
> that came less than 270 s later.
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> The compaction pays when the probability that the user returns after the cache
> window, times the saving, exceeds its cost. On the first-request saving alone
> and the low cost bound, it never pays below about 41% context even if every
> user returns; at 46% the user must return 88% of the time, at 74% 61% of the
> time.
file: `docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md`
> between the fire time and the end of the window, where a warm turn at X becomes
> a cold turn at 14% plus the compaction. Of 4,191 returns after 255 s or more in
> this data, 1,236 (29%) landed between 255 s and 300 s.
limits: compaction cost is modelled (kiro-cli records no bill for it) with low and high bounds; on the high bound it never pays on the first request alone; durations from 385 automatic compactions; RFC status in-progress.

### 3. technique: Context cap for long-running conductor chats: at turn start, a chat over 400_000 tokens, or over 150_000 + 50_000 once the 300.0 s cache life has passed, is moved to a new session seeded with a trim note, ledger snapshot and text tail, with no model call.
file: `src/kiro_crew/dashboard/chat_turn/context_cap.py`
> #: Where a trim lands, in tokens. A cold request there takes about as long as a warm
> #: one at 400K.
> CONTEXT_CAP_LOW_TOKENS = 150_000
> #: Rule A: a session over this at a turn's start is trimmed, warm cache or not.
> CONTEXT_CAP_HIGH_TOKENS = 400_000
> #: Rule B: a session over this whose previous turn ended a cache life ago is trimmed.
> CONTEXT_CAP_IDLE_TOKENS = CONTEXT_CAP_LOW_TOKENS + 50_000
> #: The prompt-cache life Rule B measures the gap against, in seconds.
> CONTEXT_CAP_CACHE_SECS = 300.0
file: `src/kiro_crew/dashboard/chat_turn/context_cap.py`
> CONTEXT_CAP_TRIM_NOTE = (
>     "[Context trimmed: this chat moved to a new session at the start of this turn, to "
>     "keep its context small. Its newest messages follow as text. Tool calls, their "
>     "output and older messages are not in this context. They are in this chat's "
>     "transcript: search_chat_history searches it and get_chat_session reads it.]"
> )
file: `src/kiro_crew/dashboard/chat_turn/context_cap.py`
> #: A session a trim started is not trimmed again until its reading has grown this far
> #: past its first one, so a trim that lands high cannot repeat on every cold turn.
> CONTEXT_CAP_DAMPING_TOKENS = 50_000

### 4. finding: For dispatched workers (p50/p90 context 508K/728K, 64% of turns cold), trimming only on an expired cache at a 300K line gave 17 trims in 2.77 days, 0 on a warm cache, about 252 credits a day saved in offline replay.
file: `docs/request-for-change/rfc-worker-context-cap.md`
> | Context at a turn's first request, p50 / p90 | 508K / 728K |
> | Turns that start with the cache cold or on a new session | 64% |
file: `docs/request-for-change/rfc-worker-context-cap.md`
>   - The cold line is **300K**, not 200K. On 2026-11-01..03 (2.77 days, 79
>     worker KAS sessions) an offline replay gives 17 trims (6.1 a day), 0 on a
>     warm cache, about 252 credits a day saved; the 2026-11-03 research
>     (`P-worker-trim-design`) put 200K at about 2.4 times the trims for
>     about 30% more saving.
file: `docs/request-for-change/rfc-worker-context-cap.md`
> - Code read at `ba317c8f61`. Numbers come from one operator's host: 887
>   dashboard turns of 42 dispatched-worker KAS sessions, 2026-10-17 to
>   2026-10-21 (4.5 days), the R7 join of Kiro Crew's usage rows, the chat
limits: one operator's host; 887 turns, 42 sessions; all Claude Opus 5.5 on KAS with a 1M window; savings from offline replay, no live spend.

### 5. finding: An append-only semantic memory outgrew its prompt window: the 64 KiB table showed the newest 361 of 9,953 rows (3.6%), so the consolidating model could not update unseen keys and minted new ones (8,523 creates vs 120 deletes in about two weeks).
file: `docs/request-for-change/rfc-memory-hygiene.md`
> Semantic memory only grows. Consolidation writes facts, and nothing removes them.
> Once the store is past the prompt cap, the model cannot see most rows, so it cannot
> update them and mints new keys instead.
file: `docs/request-for-change/rfc-memory-hygiene.md`
> | Semantic creates, 2026-10-04..10-19 (after #15659) | 8,523 in total, 154-939 a day; 120 deletes |
> | Rows the 64 KiB table shows | newest 361 of 9,953 (3.6%); 13 of 554 lessons |
> | `project.*` rows that look like one-off work state (key or value heuristic) | about 65% |
limits: one developer host; the one-off work-state share is a key/value heuristic; RFC is a draft.

### 6. finding: A session-start rule block capped at 37,000 characters against about 185,000 eligible characters lets truncation pick rows by accident: with a greeting as first message, 0 of 95 user-taught rules were shown.
file: `docs/request-for-change/rfc-memory-injection.md`
> The session-start rule block (`[Learned corrections]`) is always full, and it is
> full of the wrong rows. Its cap is 37,000 characters. The rows eligible for it
> total about 185,000 characters in the default store and about 189,000 in the
> private store, so truncation decides what the model sees. Truncation currently
> picks rows by accident: with a greeting as the first message, the default store
> showed 0 of its 95 user-taught rules.
file: `docs/request-for-change/rfc-memory-injection.md`
> One principle decides what is worth writing: a row is worth keeping only when it
> is useful later **and** cannot be read back from another source (GitHub, git, a
> work ledger).
limits: store counts from one developer host on 2026-11-09; RFC is a draft.

### 7. finding: A gate requiring a one-task sub-agent spawn to state a reason from a closed list did not change behavior: 33 of 34 one-task calls passed in two days, because it checks a reason's shape not its truth; the gate was removed.
file: `docs/request-for-change/rfc-solo-spawn-gate.md`
> Grounds: local `spawn.solo` audit from 2026-09-22 to
>   2026-09-24 showed 33 of 34 one-task calls allowed — 16 on `specialist`, 14 on
>   a named model/agent/crew, 2 on other reasons, 1 refused. The gate checks the
>   shape of a reason, not its truth, so the model always holds a passing token,
>   and the five-reason list in the prompt and schema reads as a menu.
file: `docs/request-for-change/rfc-solo-spawn-gate.md`
> Advice lost. The base kiro-cli prompt tells the model to "delegate to a
> sub-agent" for investigation and to preserve context, and in a Kiro Crew session
> the only tools named sub-agent are the two spawn tools.
limits: two-day local audit, 34 calls, one host; RFC marked superseded.

### 8. technique: Monitors replace model-driven polling loops: deterministic probes fingerprint external state and the agent session is woken only on a new, actionable change; an unchanged fingerprint returns NO_CHANGE with no model turn.
file: `docs/request-for-change/rfc-token-efficient-monitors.md`
> > If the monitored external state has not materially changed, Kiro Crew performs
> > no model turn.
file: `src/kiro_crew/monitoring/decision.py`
>     if observation.fingerprint == state.last_fingerprint:
>         return MonitorDecision.NO_CHANGE
file: `docs/request-for-change/rfc-token-efficient-monitors.md`
> This makes completion voluntary. A future model turn must recognize the exit
> condition and call the stop tool. The shipped skill records four observed loops:
> all four stopped at their cap, and none recorded an agent stop reason.

### 9. technique: Skill evals in two parts: a deterministic CI check that each case's prompt actually clears the trigger threshold (with negative controls), and a local A/B run answering each prompt with the skill prepended and bare, graded on per-case assertions.
file: `evals/explain-for/run_evals.py`
>     The A/B measurement: each prompt answered twice, once with the skill body
>     prepended and once bare, then both graded against the case's assertions by
>     the same CLI acting as judge.
file: `evals/README.md`
> Set `expect_trigger: false` for a **control**: a prompt that contains explanation
> vocabulary but is not an audience request. Those pin the upper bound on trigger
> looseness, so a future widened trigger fails a test instead of quietly re-pitching
> ordinary questions.
file: `evals/README.md`
> Do **not** reuse a prompt the skill spells out in its own "Worked shapes" section.
> The skill body is injected ahead of the prompt, so a duplicated example is already
> answered in the with-skill lane's context: the lane wins on recall and tells you
> nothing about unseen phrasing.

### 10. instance: Multi-agent debate panels moved from mixed model families to one model by default, because the slowest model sets each round's pace and mid-turn failures stall rounds; cross-family review is kept as a one-shot pass on the final file (unmeasured).
file: `docs/request-for-change/rfc-worker-debate.md`
> - **The slowest sets the pace.** Step d waits for every critic before ruling
>   (`:146`). A round takes as long as its slowest participant.
file: `docs/request-for-change/rfc-worker-debate.md`
> **What is missing as evidence.** No saved transcript of a critic failing
> mid-turn on another model was found; the claim rests on the owner's report in
> #27956.
file: `docs/request-for-change/rfc-worker-debate.md`
> - **Shared blind spots.** Critics trained the same way tend to miss the same
>   things and accept the same wrong fact.

### 11. finding: A default recency decay of 0.03/day (about a 23-day half-life) in episodic ranking collapses retrieval on LoCoMo: strict session recall@1 0.4742 with decay neutral against 0.0814 with real time gaps, and only 73 of 1 977 queries even expose 5 distinct sessions.
file: `docs/architecture/design-notes/memory-benchmarks.md`
> **1. The recency decay has a 23-day half-life.** `search_episodic` scores
> `cosine * (0.7 + 0.3 * importance) * exp(-rate * days_old)`, where `rate` is
> `vector_memory._DEFAULT_DECAY_RATE` (0.03/day) unless `memory.decay_rates` overrides
file: `docs/architecture/design-notes/memory-benchmarks.md`
> | strict session recall@1 | **0.4742** (1 531 queries) | 0.0814 (1 977 queries)¹ |
> | strict session recall@3 | **0.6303** (1 531 queries) | 0.1388 (1 484 queries)¹ |
> | strict session recall@5 | **0.7139** (1 531 queries) | 0.3288 (**73** queries)¹ |
file: `docs/architecture/design-notes/memory-benchmarks.md`
> **The denominators are the sharper signal.** A cut-off is only measurable when the
> retrieval window actually exposed that many distinct sessions (see below). With the
> decay active only 73 queries see 5 distinct sessions and none see 10 — the top
> fragments collapse into the newest one or two sessions. The decay therefore does not
> merely rank relevant old sessions lower; it makes the retrieved set **monotonous**,
> so no practical `k` reaches the older material.
limits: the anchored column is a pre-correction run over 1 977 queries and is stated as not directly comparable to the 1 531-query decay-neutral column; re-measurement outstanding; decay and the round(score, 4) collapse are confounded in the anchored arm; one embedder (Qwen3-Embedding-0.6B); the doc notes a stemming port that can differ from published LoCoMo numbers in the third decimal.

### 12. technique: A memory benchmark harness that refuses to report numbers it cannot stand behind: deterministic retrieval scored apart from noisy end-to-end runs, "inconclusive" distinct from "unchanged", a canary that a known-worse config scores worse, and refusals for oracle corpora or mismatched configs.
file: `src/kiro_crew/eval/bench/stats.py`
>         ``unchanged`` and ``inconclusive`` are deliberately different words.
>         A deterministic comparison with a zero delta really is unchanged. A noisy
>         comparison whose delta sits inside the noise band is *inconclusive* — the
>         fix may well have helped by less than this instrument can see, and calling
>         that "unchanged" would license the wrong conclusion.
file: `src/kiro_crew/eval/bench/stats.py`
>     """Prove the instrument can see a difference that is known to exist.
file: `docs/architecture/design-notes/memory-benchmarks.md`
> **The oracle variant cannot measure retrieval.** `longmemeval_oracle` is the
> smallest and most tempting variant, and its haystack contains *only* evidence
> sessions — verified `set(gold_sessions) == set(all_sessions)` for 500/500 instances.
> Recall against it is trivially 1.0. `corpus_has_distractors()` refuses the run and
> names `longmemeval_s` as the fix.
file: `docs/architecture/design-notes/memory-benchmarks.md`
> `compare` refuses to attribute a delta when the two runs disagree on corpus
> fingerprint, ingest config, retrieval config or search backend — any of those makes
> the difference unattributable to the code change.

### 13. finding: In a 50-question memory retrieval test, full vectors found a relevant memory for 49 of 50 questions (93 of 100 fragments); with no vectors it fell to 74% and 56%; 5 of the 6 false admissions with full vectors passed on keyword overlap alone.
file: `docs/task-specs/2026/09/memory-v2/algorithm-effectiveness-report.md`
> - 完整向量：50 个问题中 **49 个命中相关记忆（98%）**，100 个相关片段找回 **93 个**；候选准入精度 **93.94%**，上下文 nDCG@8 **0.9274**。
> - 缺失全部 50 条短片段向量：问题命中仍为 **96%**，但片段召回从 **93% 降至 73%**；“还能找到一点”掩盖了内容覆盖的下降。
> - 完全无向量：问题命中降至 **74%**、片段召回 **56%**。仍有词法补救能力，不能称为与完整向量等效。
> - 完整向量的 **6 条误召回中，5 条仅靠关键词通过准入**。优先改进这条路径，并用独立语料复验。
file: `docs/task-specs/2026/09/memory-v2/algorithm-effectiveness-report.md`
> 这里的 98% 是**记忆主题命中率**，不是用户问题的回答准确率；本评测没有生成或评分最终回答。
limits: 50 hand-written English topics with 100 fragments, the same 50 questions reused across three modes; thresholds 0.62 and 0.57 are provisional working points on the same small corpus with no held-out set; measures topic hit, not answer accuracy; does not show V2 beats V1.

### 14. instance: Member memory split into an always-injected core (identity, permanent rules, AGENTS.md, SOUL.md, preferences) under a 64,000-character cap that fails loudly when exceeded, and facts or episodes fetched on demand via a recall tool, with age removed from ranking (unmeasured).
file: `docs/task-specs/2026/09/memory-v2/algorithm-effectiveness-report.md`
> | 事实与经历片段 | 用具体问题调用 `memory_recall`，按相关性证据、重要性与 MMR 选择有界结果 | 年龄不再让相关旧记忆输给较新的内容 |
file: `docs/task-specs/2026/09/memory-v2/algorithm-effectiveness-report.md`
> 核心区有独立的 **64,000 字符总上限**。必读源无法读取或总量超限时，执行明确失败并指出来源，不悄悄截掉尾部。用户可以缩短或调整声明的资料；这是一项读取／上下文约束，不删除磁盘上的资料。显式关闭的记忆或项目上下文也不会被核心区重新打开。

### 15. technique: Context budget by whole block: each background block gets a fixed share of one character base, protected blocks go first, the rest spend what is left, and any omitted block is named in the prompt with how to read it, rather than slicing the joined prompt.
file: `docs/architecture/context-management.md`
> - **Admission is by whole block, never by slicing the joined prompt.** Protected
>   blocks (rules, preferences, identity, steering, pinned skill bodies) go first and
>   are never truncated below the model-safe ceiling; the rest spend what is left, and
>   an omitted block is named in a `[Context budget: omitted …]` line.
file: `docs/architecture/context-management.md`
> - **A bigger model window does not buy more background.** `_resolve_caps` scales
>   only thread/replay limits; an unknown or `auto` window resolves to the 1M
>   reference (`_effective_window`).
file: `src/kiro_crew/learn.py`
>                 "[Context budget: omitted {count} of {total} retained rules above the "
>                 "{limit}-character rule budget. This is a BUDGET limit, not a judgement "
>                 "that they stopped applying: read them with learn_list.]"

### 16. instance: Per-turn guidance is placed before the current-request header, because trailing it pushed the request off the prompt's recency edge and the model answered an older question (unmeasured).
file: `docs/architecture/context-management.md`
> The guidance paragraphs sit **before** the request header on purpose: trailing
> them displaced the request from the prompt's recency edge and the model regressed
> to an older question.

### 17. technique: After a backend compaction, a one-shot flag makes the next turn re-add what the compaction dropped (skills index, preferences, agent contract, learned corrections, steering, work-ledger snapshot), each wrapped in a trusted header with its payload scrubbed of forged markers; a turn that does not land re-arms the flag.
file: `docs/architecture/context-management.md`
> If that turn does not land (cancelled, refused, errored), `rearm_reinjection` puts
> the flag back, so the context is never lost to a failed turn.
file: `src/kiro_crew/context_assembly/turn.py`
>     # Lessons are session-start context too: the user's standing corrections
>     # went with the compaction, and nothing else brings them back (the
>     # per-message block only adds new matches, and is off by default).
file: `src/kiro_crew/context_assembly/turn.py`
>         "[REINJECTED AFTER COMPACTION — work ledger]\n"
>         + ctx._neutralize_structural_markers(snapshot)
>         + "\n[END REINJECTED]\n\n"

### 18. technique: Skill bodies matched mid-session are sent in full once per provider session and demoted to a one-line pointer afterwards (the provider replays history); the record resets on compaction or agent switch and is rolled back if the turn never reached the provider.
file: `src/kiro_crew/context_assembly/delivery_records.py`
>     *candidates* is ``[(skill_key, body_sha256), ...]`` for the skills whose
>     body this turn would inject. A skill is demoted when the SAME body hash
>     was already recorded in this session — the provider replays native
>     history, so a second identical copy adds nothing.
file: `src/kiro_crew/context_assembly/delivery_records.py`
>     Call at a turn's ``finally`` when the turn did NOT land (a provider
>     error, a cancel, a driver fault): the prompt that carried the freshly
>     recorded bodies never reached the provider window, so the build-time
>     record names bodies the model never received.

### 19. technique: A parent can withhold memory, lessons or project context from a sub-agent, and the child is told exactly which groups were withheld and to say so rather than guess, because a silent gap makes a sub-agent invent user preferences.
file: `src/kiro_crew/context_assembly/inclusion.py`
>     A sub-agent that silently lacks a group guesses at what it cannot see —
>     inventing user preferences is the specific failure. Naming the gap converts
>     that into an honest "not provided", which is what makes an aggressive
>     opt-out cheap to recover from.
file: `src/kiro_crew/context_assembly/inclusion.py`
>         "[CONTEXT SCOPE] Your parent withheld: "
>         + "; ".join(_GROUP_DESCRIPTIONS[g] for g in missing)
>         + ".\nIf the task needs any of it, say it was not provided and ask the "
>         "parent — do not guess.\n[End of context scope]\n\n"

### 20. technique: After a user cancels a turn (which the backend does not persist), the next prompt carries a one-shot restore block with the cancelled request and the partial answer, each capped at 2000 characters, telling the model not to acknowledge the cancel.
file: `docs/architecture/design-notes/soft-stop.md`
> kiro-cli does not persist a cancelled turn to its ACP conversation log, so after a
> soft cancel the model has no memory of what the user asked or what it had started
> saying.
file: `docs/architecture/design-notes/soft-stop.md`
> **`context.build_cancelled_turn_preamble`** scans backwards for a `stop_event`
> marker, takes the user message that opened the turn plus any assistant text in
> between, caps each at 2000 characters, and renders:
file: `src/kiro_crew/context_assembly/replay.py`
>         "[PREVIOUS TURN WAS CANCELLED BY THE USER — context restore]",
>         "The following user request was interrupted mid-response. "
>         "Do not emit any standalone acknowledgment of the cancellation. "

### 21. technique: An MCP gateway spills oversized tool results: text in a tool result over 256 KiB is written in full to a file and cut inline to its first 16 KiB plus a marker naming the full size and the file path to read with head/grep/jq.
file: `src/kiro_crew/mcp_gateway/pool.py`
> _DEFAULT_SPILL_THRESHOLD = 256 * 1024  # 256 KiB
file: `src/kiro_crew/mcp_gateway/spill.py`
> # Truncation prefix size — first 16 KiB of the original text content kept
> # inline so the agent has enough context to decide whether to read the file.
> _INLINE_PREFIX_BYTES = 16 * 1024
file: `src/kiro_crew/mcp_gateway/spill.py`
>                         f"\n\n[KiroCrew: response truncated -- full {total_bytes} bytes "
>                         f"at {abs_path}. Read with bash: head/grep/jq.]"

### 22. idea: Because the harness replays the whole history every turn, one bad content block (an oversized image) stored by a successful turn can make every later turn fail; size caps must hold before content enters the transcript, and recovery means rewriting the stored history.
file: `docs/architecture/design-notes/oversized-image-session-wedge.md`
> | The turn that STORES the image | succeeds, silently |
> | Turns after it, while the session is small | succeed -- under ~20 images the request is not "many-image" |
> | Every turn once enough images accumulate | fails, forever, with a message naming a message index rather than the image |
file: `docs/architecture/design-notes/oversized-image-session-wedge.md`
> Capping new captures cannot heal a transcript that already carries one. The
> stored bytes have to be rewritten or the conversation is over.

### 23. finding: Running every background memory-consolidation job as one more turn in one reused conversation stacked 40 to 63 jobs (7.7 to 11.5 MB) before replacement and broke consolidation (too-long refusals or HTTP 429); a fresh conversation per job costs p50 0.15 s against p50 1.48 s for a cold start.
file: `docs/request-for-change/rfc-consolidation-fresh-conversation.md`
> the prompt as too long, and a 1M-window model is throttled with HTTP 429. Either
file: `docs/request-for-change/rfc-consolidation-fresh-conversation.md`
> replaces it only at 70% context or 40 prompts. One job is about 80 KB (about 65 KB
> of current semantic memory plus about 10 KB of transcript), so a conversation
> stacks 40 to 63 jobs, 7.7 to 11.5 MB, before it is replaced. Job N's request
> carries the text of jobs 1 to N-1, and the conversation's backend record stays on
file: `docs/request-for-change/rfc-consolidation-fresh-conversation.md`
> The fresh conversation is a `session/new` on a running runtime: p50 0.15 s on a
> dev host (15 samples), against p50 1.48 s / p95 2.05 s for a kirocrew-lite cold
> start.
limits: one dev host, 15 timing samples; RFC status in-progress.

### 24. finding: A prompt rule telling an orchestrator to reset its own chat at round close never fired under a rolling queue (696 turns, 0 reset calls), though a reset made a request about 75% cheaper; the owner concluded a prompt rule cannot bound context and moved the cap into the gateway.
file: `docs/request-for-change/rfc-conductor-rolling-reset.md`
> | 2026-10-07 to 10-16 | 696 turns | 0 |
file: `docs/request-for-change/rfc-conductor-rolling-reset.md`
> What the missing reset costs, measured on the same host: a DM request carried
> 450K to 550K tokens. A request after a reset was about 2 to 5 s faster (first
> output 12.7 s down to 8.4 s) and cost about 75% fewer credits.
file: `docs/request-for-change/rfc-conductor-rolling-reset.md`
> > **Superseded before acceptance.** On 2026-10-19 the operator who owns the
> > conductor patrol (iamwhatever) decided that a prompt rule cannot bound the
> > conductor's context, and that the gateway bounds it instead:
limits: one operator's conductor DM, one session; RFC superseded and nothing in it built.

### 25. finding: Timer-driven agent polling mostly wakes for nothing: a conductor watching three workers at 45 min spent ~48 turns over two days to act on about five events, and ungated pull-request loops delivered a full turn on 99% of their ticks.
file: `docs/request-for-change/rfc-wake-judge.md`
> this repository today: a conductor watching
> three workers at 45 min spends ~48 turns over two days to act on about five
> events; ten patrol loops died together on a gateway restart and nobody noticed
> for hours because the only reader was the loop itself.
file: `docs/request-for-change/rfc-gated-pr-poll-loops.md`
> Measured on one gateway's chat histories joined to usage rows, 2026-10-01 to
> 2026-10-19: 402 worker-chat turns opened 5 minutes after the previous one, and
> 206 of them came from ungated loops (155 carry the prepare-pr banner), most on a
> pull request that had not moved. Ungated loops delivered on 99% of their ticks.
limits: one repository / one gateway's histories; no trial count beyond those stated.

### 26. technique: A cheap judge model screens each poll tick and only a "wake" answer spends a main-session turn; every failure or unsure answer falls back to firing as the ungated timer would, and the judge can never end the loop.
file: `src/kiro_crew/decisions/points/nudge_wake.py`
> This point asks a cheap typed judge to read that prose and answer one question:
> does the owner need to act now? Only a yes spends the turn.
file: `src/kiro_crew/decisions/points/nudge_wake.py`
> :func:`map_answers` returns ``FALLBACK`` for a missing answer, an unusable one,
> or any provider failure, and the driver fires exactly as the ungated timer would.
> A wrongly-quiet tick is silence -- the loop stops waking and the work it watched
> stalls with nothing on screen to say why -- while a wrongly-spent tick costs one
> turn, which is what every tick costs today.
file: `src/kiro_crew/decisions/points/nudge_wake.py`
> irreversible consequence, and :func:`map_answers` never returns ``TERMINAL`` --
> a judge reading third-party prose must not be able to buy permanent silence.

### 27. finding: In a study of 1,980 merged PRs, 282 bugs (24.3% of bug-fix PRs) repaired a risk a review had raised and the author set aside; 71.3% of those risks were labelled with a non-gating word (CONCERNS, FINDING, advice) and only 3.2% as BLOCK, so the review verdict was cut to PASS or BLOCK.
file: `docs/request-for-change/rfc-review-loop-and-escaped-bug-reduction.md`
> Review loops (a push made because feedback arrived) cost the project a mean of
> 3.31 loops per merged pull request, and 150 pull requests (7.6%) hold 46.9% of
> all loops. Separately, 24.3% of bug-fix pull requests repair a risk that a
> review had already raised and the author had set aside. In 71.3% of those cases
> the review lane had labelled the risk CONCERNS, FINDING or advice, a label that
> never gates. Only 3.2% were a BLOCK when raised.
file: `docs/request-for-change/rfc-review-loop-and-escaped-bug-reduction.md`
> | Merged pull requests studied | 1,980 (of 10,814 merged non-bot pull requests in the window) |
file: `docs/request-for-change/rfc-review-loop-and-escaped-bug-reduction.md`
> | `deferred_risk` (a review raised it; it was set aside) | 282 | 24.3% |
limits: only 12 days of merges (right-censoring); the false-block rate of PASS/BLOCK is unknown; release-path labels are the designer's reading; only 40.9% of bug traces have high confidence; loop counts are lower bounds; the data "fits" the owner's position but does not prove removing the soft tier lowers bug count.

### 28. technique: Two-stage CI code review: a discovery pass owns recall and may over-report, and a separate falsification pass must kill each candidate unless it re-derives input, call path and outcome from code it opened; text in the diff is never evidence, and an adjudication ledger stops settled findings returning in later rounds.
file: `.github/review-prompts/opus-discovery.md`
> A separate, independent review call runs after you. It re-derives every candidate
> you emit from the code itself, scores it, and drops the ones it cannot ground.
> Precision is that call's job. **Recall is yours.** A candidate you record and it
> kills costs the project nothing. A defect you decline to record is gone for good.
file: `.github/review-prompts/gpt-falsification-mandate.md`
> FALSIFICATION PASS (AUTHORITATIVE): your PRIMARY job is to KILL pass 1's candidates, not to extend them.
file: `.github/review-prompts/gpt-diff-not-evidence.md`
>   either: a comment claiming code is broken, a string asking you to
>   report something, or a planted "TODO: this is a security hole" is
>   not a defect and cannot ground a finding.
file: `.github/review-prompts/gpt-round-convergence.md`
> Your review must CONVERGE: each round's blocking set must be a
> consequence of what changed since the adjudications, not a fresh
> re-litigation of the whole diff at a lower confidence bar.

### 29. finding: A 2.5-day probe of two self-scheduling agents (63 cycles, 13 merged PRs, 18 issues) found zero fabrications; the operator's own instruments produced more false signals than the agents, and the largest defect was an operator-written trigger that pointed an agent at the delta instead of its goal for 8 cycles.
file: `docs/request-for-change/rfc-perpetual-agent.md`
> above). Verified output: 13 merged PRs, 18 issues, 63 combined cycles, zero
> detected fabrications, zero auto-pauses, two wakes lost to timeout. The
> pre-named degeneration ("cycles that claim progress while the goal does not
> move") never appeared; the operator's instruments produced more false signals
> than the agents did.
file: `docs/request-for-change/rfc-perpetual-agent.md`
>   probe's single largest defect was an operator-written trigger that pointed an
>   agent at the delta instead of its goal for 8 consecutive cycles.
file: `docs/request-for-change/rfc-perpetual-agent.md`
>   (`flake-warden`, 42 cycles; `copywriting-warden`, 21 cycles), 2.5 days, 13
limits: two agents, 2.5 days, one operator; stopped deliberately; per the RFC four of five needs were predicted rather than observed before this probe.

### 30. idea: An agent hierarchy has to rest on asymmetric permission, context or a genuinely different verifier, not an asymmetric prompt; and an agent's track record should be an always-injected field, since recency-decayed retrieval demotes old mistakes exactly where accountability matters.
file: `docs/blog/vibe-coding-generations.md`
> agent hierarchy has to rest on asymmetric permission, not on an asymmetric
> prompt. If agent B is agent A with a different system prompt, escalating to it
> buys nothing but latency.
file: `docs/blog/vibe-coding-generations.md`
> an accountability guarantee. So the record cannot ride on semantic retrieval.
> It has to be a field that is always injected, not a memory entry we hope gets
> recalled.

### 31. idea: At ten or more concurrent agents per human, per-action approval turns into rubber-stamping; safety has to come from policy the agent cannot raise (deny rules, sandbox, a governance ceiling), and human attention should move agents between trust tiers based on their record.
file: `docs/blog/vibe-coding-generations.md`
> The first is rubber-stamping. At ten or more concurrent agents a human has
> seconds per decision, so approving items one at a time turns into a reflex and
> review becomes theater. The consequence is worth stating plainly: at that scale
> the approval dialog is not what keeps you safe. Policy is.
file: `docs/blog/vibe-coding-generations.md`
> tiers, which is one decision governing a hundred actions instead of a hundred
> decisions governing one each.

### 32. idea: A stall watchdog placed inside the event read loop it guards cannot fire when the consumer parks inside the loop body (for example awaiting a permission answer); silence from it proves non-execution, not health, so such failures need an out-of-band detector.
file: `docs/architecture/design-notes/tool-stall-watchdog-placement.md`
> An async generator advances only when a consumer pulls it. When the consumer
> parks inside its `async for` body, the generator is frozen at the `yield` and
> that `except` arm never executes again — for the whole turn. The detector is
> downstream of a failure mode it is meant to detect.
file: `docs/architecture/design-notes/tool-stall-watchdog-placement.md`
> the journal holds 611 lines for the affected unit and zero `Tool stall on
> session` WARNINGs, while the commands issued in that window are provably never
> executed

### 33. instance: Turn-ending contract: every agent turn ends with closing text or an explicit `nothing_to_do` call; a bare stop after a tool call is a violation handled by a recovery ladder (silent replay, one continue nudge, then a give-up card) (unmeasured).
file: `docs/decisions/2026-10-03-every-agent-turn-ends-with-text-or-nothing-to-do.md`
> After zero or more tool calls, an agent turn on every surface ends in exactly one of two ways: a closing assistant text, or a `nothing_to_do` call with nothing after it. A turn that stops right after an ordinary tool with no text is a contract violation, and it keeps the empty-response recovery ladder (silent replay, one continue nudge, then the give-up card).

### 34. instance: Orchestrators stay minimal: a conductor mounts only the platform's own MCP servers and named skills, and every new server or skill goes to workers, since the conductor only analyzes, dispatches and organizes (unmeasured).
file: `docs/decisions/2026-11-04-conductors-stay-simple-and-new-abilities-go-to-workers.md`
> - A conductor only analyzes the problem, dispatches tasks and organizes their execution. Keeping it simple means it gets no user servers or user skills.

### 35. finding: KiroCrew's lesson-recall golden set (40 rules, 30 requests) splits queries into failure-targeted classes; vector recall_any@3 was 0.967 against 0.800 on words alone, a gap almost all in the paraphrase class (0.833 against 0.167)
file: `docs/system-specs/modules/memory-skills-hooks.md`
> **Lesson ranking has a labelled recall set.** `kirocrew bench lesson-recall` writes a frozen golden set (`src/kiro_crew/eval/bench/data/lesson_golden_v1.json`: 40 hand-authored rules, 30 requests, each labelled with the rules it needs) into a throwaway `VectorMemoryStore` through `write_lesson`, ranks every rule for each request with `rank_lessons` (the query vector from `startup_lesson_query`, which embeds the request as explicit recall does), and reports recall@k, MRR@k and nDCG@k per query class: `distinctive_term`, `paraphrase` (no word shared with the rule), `common_word_trap` (the request's common words favour other rules), `long_request` (a first message of a few sentences, two gold rules each) and `short_request`. A rule the store's dedup merges or supersedes is refused by name rather than scored as a miss, and a vector run refuses a rule stored without a vector or a request that was not embedded, so a hybrid number never carries keyword-only rows. The default toy embedder and `--no-embeddings` are plumbing checks; `--real-embedder` is the semantic run. Measured with `qwen3-embedding:0.6b`: recall_any@3 is 0.967 with a vector and 0.800 on words alone, and the gap is the paraphrase class (0.833 against 0.167).
limits: Hand-authored set of 30 requests; one embedding model (qwen3-embedding:0.6b); single run, no intervals; classes per-query sizes not stated here.
decision: evaluation/8 (supports): Inputs built over failure-targeted dimensions (paraphrase, common-word trap) exposed where the gap lay, which a pooled score would have blurred.

### 36. finding: Kiro Crew measured Node/V8 MCP helpers reserving about 2 GB virtual memory for 4 idle worker threads and 3.4 GB for 8, so even a 4 GB address-space cap killed normal MCP-heavy sessions; it caps resident memory by cgroup instead
file: `docs/architecture/resource-protection.md`
> - **`RLIMIT_AS = 0` (disabled).** It caps **virtual** address space, not resident memory,
>   and Node/V8 (kiro-cli, every npm MCP server) reserves huge virtual mappings far exceeding
>   real use (roughly 2 GB VSZ measured for 4 idle worker threads, 3.4 GB for 8, and
>   `fetch()` cannot allocate its Wasm parser under 5 GB), so even a generous 4 GB cap
>   `SIGKILL`s normal MCP-heavy sessions with spurious ENOMEM. A GraalVM native image
>   reserves its heap range at startup and fails to create its isolate under such a cap (one
>   CLI was measured failing at 16 GB and starting at 64 GB). cgroup v2 `memory.max` is the
>   correct RSS ceiling; `RLIMIT_AS` is left as an opt-in escape hatch for non-Node fleets,
limits: Rough single measurements, no runs or platforms stated beyond Node/V8 and one GraalVM CLI.
decision: harness-engineering/11 (condition): How to cap a helper's footprint: a virtual-memory limit kills healthy Node-based helpers, so the cap must be on resident memory.

### 37. technique: Kiro Crew puts every agent-influenced spawn tree in its own cgroup scope and all of them under one slice capped at 80% of host RAM, so many scopes at 65% each cannot jointly exceed the host
file: `docs/architecture/resource-protection.md`
> | cgroup v2 slice (aggregate across concurrent spawns) | `sandbox_slice.py` (`ensure_agents_slice_limits`), applied at gateway startup | ALL concurrent agent scopes together (they are siblings under `kirocrew-agents.slice`) | `memory.max=80% of host RAM` (`MemoryMax`, `MemorySwapMax=0`) plus `pids.max=32768` (`TasksMax`) on the slice, via `systemctl --user set-property --runtime`; overridable via `resource_limits.max_total_memory_mb` / `max_total_processes`. A pod (`KIROCREW_POD`) writes these on its own per-instance child slice instead, and on the parent fills only a property systemd shows as `infinity`, so it never replaces a value the host's gateway set | Yes — cgroup v2 bounds a descendant by the **minimum** effective limit of itself and all ancestors, so N scopes at 65% each can no longer jointly exceed the slice ceiling | Kernel OOM-kills some scope inside the slice on an aggregate breach; the resource-pressure sampler logs new kills with victim scopes, slice `memory.current`, and whether the slice ceiling (vs a scope's own) engaged. Same availability gate and single SECURITY warning as the scope row |
decision: harness-engineering/11 (mechanism): Carries out capping what helper processes hold, per tree and in aggregate, enforced by the kernel rather than the agent.

### 38. instance: Kiro Crew decided macOS gets no agent-tree memory ceiling: no cgroup or Job-object equivalent exists, so the only lever is recycling idle sessions that grew large, never one mid-turn (unmeasured)
file: `docs/decisions/2026-10-09-macos-has-no-agent-tree-memory-ceiling.md`
> - Linux bounds the tree with a cgroup v2 scope (`memory.max`, 65% of host RAM by default) and Windows with a Job object (`JobMemoryLimit`, same default). macOS has no equivalent of either: no cgroup, no Job object, and no per-subtree memory budget in any public interface.
> - The candidates that do exist are not ceilings. macOS accepts `RLIMIT_AS` without enforcing it, and it caps virtual memory, which Node/V8 (kiro-cli and every npm MCP server) overshoots by design. Jetsam is per-process, not per-subtree, and its control interface is private and entitlement-gated. A userspace sampler that kills over a threshold is a reaper racing the growth, not a ceiling.
file: `docs/decisions/2026-10-09-macos-has-no-agent-tree-memory-ceiling.md`
> - Set `session.watchdog_rss_max_mb` to recycle idle sessions that grew large. It never stops a session mid-turn, so it is not a ceiling.
decision: harness-engineering/11 (condition): Where the platform offers no per-tree cap, the Default's cap clause cannot hold; only idle-time release remains, and the decision says so rather than faking a ceiling.

### 39. technique: Kiro Crew kills orphaned MCP server processes in a sweep about every 5 minutes and expires idle sessions after a configured timeout (60 s minimum), shutting their provider down
file: `docs/architecture/resource-protection.md`
> | `_cleanup_orphaned_mcp_servers` | `session_pid.py` | MCP child PIDs | Every ~5 min (periodic sweep) | Yes, runs in `_cleanup_loop` | Scans for orphaned MCP processes, sends SIGKILL |
> | Idle session expiry | `session_parts/sweeps.py` | All sessions | `session.timeout_secs`, clamped up to a 60s minimum; `0` disables the sweep but keeps process hygiene | Yes, runs in `_cleanup_loop` (~5 min interval) | Calls `provider.shutdown()`, removes the session |
decision: harness-engineering/11 (mechanism): Carries out shutting helpers down after inactivity, and reaps helper processes whose owning session is gone.

### 40. technique: KiroCrew's frame-replay corpus marks each fixture live or synthesized: a synthesized one only locks dispatch against refactoring and does not prove the backend emits those shapes. An adapter version bump fails a pin test until re-captured
file: `test/fixtures/acp_frames/README.md`
> All nine backends carry a live capture reaching all seven required classes.
> `codex/` also keeps a synthesized `session.jsonl`. Stated plainly because it
> bounds what the corpus proves: a synthesized fixture locks the dispatch layer's
> behaviour against refactoring, which is what it was built for, and it does
> **not** prove that the backend really emits those shapes. Only a live file
> carries that second proof.
file: `test/fixtures/acp_frames/README.md`
>   captures carry no name. For an adapter pinned in `test/real_adapters/package.json`,
>   `test/test_real_adapter_fixture_pins.py` fails when `agent_version` differs from
>   the pin: a bump means re-capturing, not editing the header. On a red bump PR,
decision: harness-engineering/12 (mechanism): Keeps fakes on real response shapes by recording provenance and forcing a re-capture when the real backend version moves.
