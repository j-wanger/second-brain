---
repo: kirodotdev__KiroCrew
url: https://github.com/kirodotdev/KiroCrew
commit: e648fad6c3b4075f1e1b99342bfc6edc5a7e9b7b
studied: 2026-11-16
files_read: [README.md, evals/README.md, evals/explain-for/run_evals.py, docs/request-for-change/rfc-idle-compaction-before-cache-expiry.md, docs/request-for-change/rfc-worker-context-cap.md, docs/request-for-change/rfc-memory-injection.md, docs/request-for-change/rfc-memory-hygiene.md, docs/request-for-change/rfc-token-efficient-monitors.md, docs/request-for-change/rfc-worker-debate.md, docs/request-for-change/rfc-attended-turn-cap.md, docs/request-for-change/rfc-solo-spawn-gate.md, docs/request-for-change/rfc-autopilot-stage-budgets.md, src/kiro_crew/dashboard/chat_turn/context_cap.py, src/kiro_crew/mcp_tools/spawn.py, src/kiro_crew/monitoring/decision.py]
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
