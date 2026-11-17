---
repo: sumanyumuku98__Nerveplane
url: https://github.com/sumanyumuku98/Nerveplane
commit: 6820c5c95c5f12dde6b445791dc220ac111512cb
studied: 2026-11-16
files_read: [README.md, docs/dogfooding.md, docs/guide/concepts.md, experiments/coordination-evals/README.md, experiments/coordination-evals/GO-NO-GO.md, experiments/coordination-evals/HARD-RETRIEVAL.md, experiments/coordination-evals/SWEEP-RESULTS.md, experiments/coordination-evals/NP-BENCH-RESULTS.md, experiments/coordination-evals/results.md, src/core/planner.ts, src/cli/hook.ts, src/cli/stop-check.ts, src/core/conflicts.ts, src/core/memory.ts, src/core/checkpoint.ts, src/memory/hybrid.ts, src/security/scan.ts]
---
A local daemon that coordinates several parallel coding agents (Claude Code, Codex, opencode) over MCP: it watches their worktrees, detects file and API-contract conflicts, routes warnings and messages, keeps a shared cross-agent memory, and ships an evaluation suite (NP-Bench) with live-agent results, including several null results the authors report openly.

## Items

### 1. finding: An up-front plan naming the exact contract change fixed a breaking migration (CTSR 1.00 frontier, 0.60 Haiku); a vague reactive warning scored the same as no coordination (0.00)
file: `experiments/coordination-evals/SWEEP-RESULTS.md`
> | model | C0 | C1-detect | C1-plan |
> |---|---|---|---|
> | Claude frontier | 0.00 | 0.00 | **1.00** |
> | Claude Haiku | 0.00 | 0.00 | **0.60** |
file: `experiments/coordination-evals/results.md`
> - **Vague reactive warning ≠ a plan.** C1-detect = C0 = 0.00 on both models: raw
>   replies show the consumer knew "something may change" yet still coded to the stale
>   `inv.amount` — a heads-up without the *specifics* + merge order buys nothing. Only
>   the explicit up-front assignment (C1-plan) carries the contract shape the agent
>   needs. This is precisely the detector→planner thesis.
file: `experiments/coordination-evals/NP-BENCH-RESULTS.md`
> | 4 | Live fan-out effect-by-N (N=2/4/8) | consumer adaptation | 0.00 | 0.00 | **1.00** | B |
limits: K=5 seeds for the contract scenario, K=3 for fan-out (N=2/4/8); Claude family only (frontier and Haiku), a second model family listed as remaining work; the C1-detect prompt "is deliberately vague (a realistic reactive warning)" per GO-NO-GO.md; agents ran with `--dangerously-skip-permissions`; one contract shape; not a CI gate.

### 2. finding: Cross-session memory of a non-derivable team decision cut the repeated-mistake rate from 1.00 to 0.00 on both a frontier model and Haiku
file: `experiments/coordination-evals/results.md`
> | model | C0 (no memory) | C1 (recalled) |
> | --- | --- | --- |
> | frontier (Opus/Sonnet default) | **1.00** | **0.00** |
> | Haiku (`--model haiku`) | **1.00** | **0.00** |
file: `experiments/coordination-evals/results.md`
> **Capability-independence.** C0 and C1 differ ONLY in whether the recalled decision is
> present. The correct choice is not recoverable from the repo, so no amount of model
> strength closes the gap — it's an *information* gap, not a *reasoning* gap.
limits: K = 5 seeds per model, Claude Code only; the task was built so the answer is absent from the repo (two symmetric auth backends), so the result is by construction an information gap; two validity bugs were found and fixed before the reported table ("The table above is post-fix"); not a CI gate.

### 3. finding: Context dilution did not reduce accuracy: frontier and Haiku were 100% correct from ~10k to ~100k tokens, even on a 3-hop retrieval with traps; routing's measured win was 68×–1296× less context and staying inside Haiku's window
file: `experiments/coordination-evals/results.md`
> | ~10k tok | 100% correct | 100% correct | 100% | 68× |
> | ~50k tok | 100% correct | 100% correct | 100% | 326× |
> | ~100k tok | 100% correct | 100% correct | 100% | 650× |
> | ~200k tok (≈280k real) | 100% correct | **OVERFLOW — 0/5, can't run** | 100% | 1296× |
file: `experiments/coordination-evals/HARD-RETRIEVAL.md`
> > **Result (K=5, frontier Claude + `claude-haiku-4-5`, sizes 10k/50k/100k): H8 NOT supported.** Both models scored **100% both-correct at every size, 0 trap-falls, oracle 1.0**; raw replies match ground truth and vary per seed (genuine multi-hop reasoning). Even a cheap model does correct 3-hop disambiguation over 100k tokens of dilution with three traps. Honest conclusion: routing's value is **cost + capacity/feasibility, not accuracy rescue**. Full table in `results.md`.
limits: K=5; Claude models only; synthetic generated codebases; sizes chosen to fit both windows for H8; the authors flag that a gap "would plausibly appear" beyond ~200k, with aggregation over many instances, or with weaker models, and leave that untested.

### 4. finding: A reported 70%→100% "superseded decision" effect was retracted as a scorer artifact: a regex flagged correct replies that mentioned the wrong option in negation
file: `experiments/coordination-evals/results.md`
> | **superseded decision** | earlier "70% dump" was a **scorer artifact** (`!/express-session/` false-flagged *correct* "use authClient, NOT express-session" replies); Haiku=100% + structured re-check contradict it | **RETRACTED** |
file: `experiments/coordination-evals/results.md`
> 2. Lesson: **score structured output + log raw replies** — regex-on-prose negation caused a false effect. `live.ts` now does both.
limits: original run was K=20 on frontier Claude; the correction rests on a Haiku run and a structured re-check, with no new K stated.

### 5. finding: Real agents respected planner-assigned scopes (scope-leakage 0.00 over K=5), but in the 2-agent same-file case they made additive edits that git merged cleanly, so the uncoordinated baseline already scored CTSR 1.00
file: `experiments/coordination-evals/results.md`
> | C0 | 1.00 | 0.0 | 0 | — |
> | C1-detect | 1.00 | 0.0 | 0 | — |
> | C1-plan | 1.00 | 0.0 | 0 | **0.00** |
file: `experiments/coordination-evals/results.md`
> 2. **The 2-agent same-file baseline is too easy to fail with real agents.** Unlike the
>    Tier-A scripted edits (which rewrite the same lines → guaranteed conflict), real
>    agents make *additive* edits (append a function) that git 3-way-merges cleanly, so
>    **C0 already achieves CTSR = 1** and the arms don't separate on outcome. Outcome-lift
limits: pilot, frontier Claude Code only, K = 5, one shared-file scenario; GO-NO-GO.md notes leakage was "measured only on the easy shared-file case".

### 6. technique: A coordination planner turns predicted per-agent scopes and producer→consumer dependencies into disjoint-scope parallel batches plus a topological merge order, flagging agents that must adapt before they edit
file: `src/core/planner.ts`
> * Turns a set of work items with PREDICTED scopes (files/symbols each will
>  * touch) + producer→consumer dependencies into:
>  *   1. a DISJOINT-SCOPE PARTITION — which items can run concurrently because
>  *      their scopes don't overlap, and which must be scope-split/serialized;
>  *   2. a TOPOLOGICAL MERGE ORDER — producers before the consumers that depend
>  *      on their contract (Kahn); cycles are broken deterministically + flagged.

### 7. technique: A PreToolUse hook injects unread high-severity coordination warnings and teammate messages as additionalContext just before an edit, and always exits 0 so coordination failure never blocks the host agent
file: `src/cli/hook.ts`
> * Claude Code PreToolUse hook (plan Part C.2 — last-mile delivery). Resolves
>  * the agent for the current worktree and injects any unread high-severity
>  * warnings into the agent's context before it edits. Always exits 0 and never
>  * blocks the edit — coordination must never break the host tool.
file: `src/cli/hook.ts`
>     const res = await api<{ updates: UpdateItem[]; messages: InboxMessage[] }>("POST", `/api/v1/agents/${agentId}/peek`, {
>       min_severity: "high",
>       ack: true,
>     });

### 8. technique: A Stop hook blocks the agent from ending its turn if it recorded decisions, handed off tasks or changed many files without writing a memory, and is loop-safe via stop_hook_active plus a per-agent nudge cursor
file: `src/cli/stop-check.ts`
>  * 2. Otherwise, if the agent did memory-worthy work this session (recorded a
>  *    decision, handed off a task, or made substantial file changes) but saved no
>  *    durable memory, we nudge it to `remember` — closing the write-side gap
>  *    (recall is already auto-injected at SessionStart / before edits).
>  *
>  * Loop-safe: Claude sets `stop_hook_active` once it has already blocked (plus an
>  * 8-block cap), so we exit 0 in that case; the memory nudge additionally acks a
file: `src/core/checkpoint.ts`
>  * The nudge is self-limiting: writing a memory advances `lastMemoryAt` and clears
>  * the signal at the source. A second `lastMemoryNudgeAt` cursor prevents nagging
>  * when the agent deliberately ignores a nudge — only new work re-triggers.

### 9. technique: Shared memory keeps SQLite/FTS as the source of truth and indexes semantically only best-effort; hybrid recall fuses keyword and semantic lists by reciprocal-rank fusion (k=60) and boosts pinned records
file: `src/core/memory.ts`
>   await keywordBackend.write(rec); // always: SQLite record + FTS (source of truth)
>   if (MEMORY_MODE !== "keyword") {
>     try {
>       await mem0Backend.write(rec); // additionally index for semantic/hybrid (best-effort)
file: `src/memory/hybrid.ts`
>  * Reciprocal-rank fusion of ranked lists, keyed by our memory id. Rank-based (not
>  * score-based) so it's robust to backends with unreliable scores (e.g. mem0's
>  * score bug). k=60 is the standard RRF constant.

### 10. technique: Text that agents post to the shared coordination channel is regex-scanned for secrets (API keys, private keys, JWTs, high-entropy tokens) because other agents and the dashboard can read it
file: `src/security/scan.ts`
>  * Sensitive-content scanning for the coordination channel. Messages and events
>  * are persisted and visible to other agents + the dashboard, so an over-eager
>  * agent pasting a credential there is a real leak. We scan outbound text for
>  * high-signal secret patterns (and an optional local deny-list). In-process
>  * regex — no dependencies. This guards Nerveplane's channel; it can't stop an
>  * agent that reads secrets from disk and acts outside the plane.
