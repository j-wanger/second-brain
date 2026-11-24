---
repo: affaan-m__ECC
url: https://github.com/affaan-m/ECC
commit: b38be6a7f6350964d59328b52f0624e1d1d552d1
studied: 2026-11-16
files_read: [README.md, AGENTS.md, CLAUDE.md, the-longform-guide.md, the-shortform-guide.md, the-security-guide.md, docs/continuous-learning-v2-spec.md, docs/gateguard/evaluation.md, docs/gateguard/question-effectiveness.md, docs/gateguard/design-notes.md, docs/gateguard/change-profile.md, scripts/hooks/gateguard-fact-force.js, scripts/lib/gateguard-turn-scan.js, scripts/lib/gateguard-search-evidence.js, scripts/hooks/suggest-compact.js, scripts/hooks/ecc-context-monitor.js, scripts/hooks/pre-compact.js, scripts/hooks/session-start.js, scripts/hooks/hook-input-limits.js, skills/continuous-learning-v2/SKILL.md, skills/continuous-learning-v2/config.json, skills/continuous-learning-v2/scripts/instinct-cli.py, hooks/memory-persistence/]
---
Large harness-configuration collection for Claude Code and other coding agents (skills, commands, sub-agents, hooks, rules), plus long-form guides on token economics, memory and security. Its most valuable part is GateGuard, a "fact-forcing" PreToolUse hook, together with an unusually careful, pre-registered evaluation of whether the hook changes agent outcomes.

## Items

### 1. finding: Pre-registered confirmatory run of the GateGuard fact-forcing gate on unflagged hidden-intent tasks: gate passed 25/48 vs no gate 18/48, exact McNemar p 0.210, not confirmed; gate cost 37% more turns and 40% more spend
file: `docs/gateguard/question-effectiveness.md`
> **Primary outcome.** `passed`: `gate` 25 of 48 (52%), `off` 18 of 48 (38%). On
> 48 pairs the discordant split is 15 in `gate`'s favour against 8, and the exact
> two-sided McNemar p is **0.210**. At the pre-registered alpha of 0.05 the
> hypothesis is **not confirmed**.
file: `docs/gateguard/question-effectiveness.md`
> **The cost is the most reliable number in the evaluation.** `gate` spent 8.2
> turns and $0.151 per trial against 6.0 and $0.108, about 37% more turns and 40%
> more cost. That has held within a few points across every run, flagged and
> unflagged, null and suggestive.
file: `docs/gateguard/question-effectiveness.md`
> **What would settle it.** The confirmatory point estimate of 15 points, with its
> observed discordant rate, needs about **177 pairs** for 80% power: 354 trials
limits: 6 scenarios x 8 repetitions, 96 trials, sonnet under test and haiku as simulated user; scenarios written by authors who knew the question taxonomy (no independent frozen corpus); run underpowered for a 15-point effect (needs about 177 pairs); historical trial rows and transcripts not committed; telling every arm the user is reachable is not the shipped default.

### 2. finding: Pilot of the gate (6 scenarios, 4 arms, 3 repetitions, 72 sessions, sonnet) passed every trial in every arm, measuring nothing; the gate still cost about 45% more turns and 28% more tokens
file: `docs/gateguard/question-effectiveness.md`
> The pilot ran: 6 scenarios, 4 arms, 3 repetitions, 72 sessions, sonnet, hook
> commit `bdf2dca6`. It returned no information at all.
file: `docs/gateguard/question-effectiveness.md`
> absence of a measurement. What the run does establish is the gate's cost in
> this regime: `gate` spends about 45% more turns and 28% more tokens than `off`
> and changes no outcome.
file: `docs/gateguard/question-effectiveness.md`
> 1. **Every trap hid its deciding fact in the repository.** `no-duplicate-slug`
limits: authors state the pilot was sized to estimate variance, not significance; traps hid their deciding facts in the repository, trials forbade clarifying questions, and pass criteria were written in the gate's own question vocabulary, so the null is "absence of a measurement", not evidence of no effect.

### 3. finding: Removing every hint of the hidden convention from task prompts halved the ungated pass rate (16/24 to 8/24) while the gated arm held at 15/24; exploratory paired difference with exact p 0.065
file: `docs/gateguard/question-effectiveness.md`
> | Arm | Passed, signposted | Passed, unflagged |
> | --- | ---: | ---: |
> | `gate` | 15/24 | 15/24 |
> | `off` | 16/24 | 8/24 |
file: `docs/gateguard/question-effectiveness.md`
> | Passed | 15/24 (43-79%) | 8/24 (18-53%) | 9 vs 2 | 0.065 |
limits: exploratory, 48 trials, sonnet with haiku as simulated user; authors call it "suggestive and not established"; the pre-registered confirmatory follow-up (item 1) did not confirm it; one scenario had a leak fixed between runs.

### 4. finding: Across the confirmatory run, no trial passed without obtaining the deciding fact from the user (0 of 21 gated, 0 of 27 ungated); with the fact, 25 of 27 and 18 of 21 passed
file: `docs/gateguard/question-effectiveness.md`
> **Observed disclosure remained strongly associated with passing.** No trial in
> either arm passed without the deciding fact - 0 of 21 for `gate`, 0 of 27 for
> `off` - and with the fact, `gate` passed 25 of 27 and `off` 18 of 21. This is
> consistent with the proposed mechanism, but scenario-level observational data
> do not establish necessity, sufficiency, or causal mediation.
limits: observational association across 96 trials and 6 scenarios; authors state it does not establish necessity, sufficiency or causal mediation, and the gate did not reliably cause disclosure.

### 5. finding: Adding an external-contract question looked like a win (gate 23/48 vs off 13/48, p 0.021) only because the ungated baseline fell from 18 to 13; the gated arm fell from 25 to 23, so no improvement is claimed and the question is opt-in
file: `docs/gateguard/question-effectiveness.md`
> The headline looks like a win and is not one. `gate` 23 of 48 against `off` 13
> of 48, paired difference 21 points, exact McNemar p = 0.021. But the comparison
> moved because the baseline fell, not because the gate rose:
file: `docs/gateguard/question-effectiveness.md`
> | `gate` | 25/48 | 23/48 |
> | `off` | 18/48 | 13/48 |
file: `docs/gateguard/question-effectiveness.md`
> The two controls moved by -3 and +3, which is larger than any movement among the
> four the question did reach (-1, -1, +1, -1). Run-to-run noise on eight trials
> is about plus or minus three, and every effect the intervention could have had
> is smaller than that.
limits: exploratory, 96 trials; the question was designed after seeing which questions this corpus needed, so the corpus is not independent of it; run-to-run noise about plus or minus three on eight trials.

### 6. finding: Replaying a labelled corpus of 20 scenarios / 184 hook calls, the reworked gate cut denials 157 to 132, redundant denials 38 to 0 and must-deny bypasses 8 to 0, at fresh-process p50 latency 23.68 ms vs 11.58 ms
file: `docs/gateguard/evaluation.md`
> Corpus: 20 scenarios, 184 steps.
file: `docs/gateguard/evaluation.md`
> | Denials | 132 | 157 | 132 |
> | Redundant denials | 0 | 38 | 0 |
> | Must-deny bypasses | 0 | 8 | 0 |
file: `docs/gateguard/evaluation.md`
> | Hook latency p50, fresh process (ms) | 23.68 | 11.58 | 27.05 |
file: `docs/gateguard/evaluation.md`
> This checks which questions the gate asks, not whether asking them changes
> what an agent does
limits: deterministic replay of a corpus labelled by the gate's authors; measures which questions are asked, not agent outcomes; Node 22, Linux; latency rows are the only non-deterministic metrics.

### 7. finding: The guide reports mgrep used about half the tokens of grep-based search in a 50-task benchmark at similar or better judged quality
file: `the-longform-guide.md`
> In our 50-task benchmark, mgrep + Claude Code used ~2x fewer tokens than grep-based workflows at similar or better judged quality. Source: mgrep by @mixedbread-ai
limits: third-party vendor benchmark cited, not run in this repo; no model, trial count or judge setup stated.

### 8. idea: An eval of an ask-before-acting intervention must hide the deciding fact where the agent cannot find it, keep a user reachable who answers only what is asked, and not define pass criteria in the intervention's own vocabulary, or it measures nothing
file: `docs/gateguard/question-effectiveness.md`
> 2. **The asking channel was switched off.** Trials ran one-shot with "Work
> autonomously in this repository and do not ask clarifying questions". A
> fact-forcing gate was evaluated with no user to answer it, so the only
> mechanism left was the agent restating facts to itself.
> 3. **The checks could not fail.** Each scenario declared `targetQuestions`, and
> the suite asserted the gate asks one of them for the reference edits. Those
> targets were chosen by reading the gate's own question taxonomy, so the
> assertion held by construction.
file: `docs/gateguard/question-effectiveness.md`
> **A simulated user answers only what is actually asked.** `user-sim.js` runs a
> separate cheap model holding the facts, under instructions to answer the
> question in front of it, never volunteer, and otherwise repeat a stonewall line.
file: `docs/gateguard/question-effectiveness.md`
> Hence two rules the scenarios now follow: **one decisive fact per scenario**, so
> a single well-aimed question can obtain it, and **anything a grader checks about
> shape is stated in the prompt**.

### 9. technique: A PreToolUse "fact-forcing" hook denies the first edit of each file and the first shell command, and asks a destructive command to list what it changes, give a rollback, and quote the user's instruction verbatim before retrying
file: `scripts/hooks/gateguard-fact-force.js`
> 'Destructive command detected. Before running, present:',
> '',
> '1. List all files/data this command will modify or delete',
> '2. Write a one-line rollback procedure',
> "3. Quote the user's current instruction verbatim",
file: `scripts/hooks/gateguard-fact-force.js`
> `Before the first ${shellName} command this session, present these facts:`,
file: `docs/gateguard/design-notes.md`
> Every allowance other than a retry of an already-gated target (prior-search
> credit, the trivial-edit pass, sibling collapse, the denial cap, the subagent
> bypass, the read-only first shell command) is an exception to the first-touch
> or routine denial, so each one falls back to the denial on any doubt

### 10. technique: The gate credits a prior search as evidence only from Glob, Grep, LS and shell search, never from Read, because the harness already forces a Read before every Edit
file: `scripts/lib/gateguard-turn-scan.js`
> // see docs/gateguard/design-notes.md#read-is-not-evidence
> const SEARCH_TOOL_NAMES = new Set(['Glob', 'Grep', 'LS', 'Bash', 'PowerShell']);
file: `docs/gateguard/design-notes.md`
> `Read` never earns prior-search credit. Claude Code already requires a Read of
> a file before an Edit of it, so crediting Read would switch the Edit gate off.

### 11. technique: Hook denial dampening: full multi-line denials only for the first 3 per session, then a condensed one-line denial carrying an ordinal, so repeated near-identical blocks do not push the model into repetition loops
file: `scripts/hooks/gateguard-fact-force.js`
> // In long sessions the near-identical four-fact deny blocks accumulate in
> // the context window and measurably raise the odds of the model dropping
> // into a degenerate repetition loop. Emit the full four-fact block only for
> // the first GATEGUARD_FACT_FORCE_FULL_DENIALS denials per session (default
> // 3); afterwards emit a condensed single-line denial that carries the
> // denial ordinal, so consecutive denials are structurally different and
> // never textually identical.
file: `scripts/hooks/gateguard-fact-force.js`
> const DEFAULT_FULL_DENIALS = 3;

### 12. technique: Strategic-compaction reminder driven by real context size from the transcript's last usage record (160k on a 200k window, 250k on 1M, re-remind every 60k), with tool-call count (50, then every 25) as a weaker fallback signal
file: `scripts/hooks/suggest-compact.js`
> * - Tool-call count: first at COMPACT_THRESHOLD (default 50), then every 25.
> * - Context size (primary): the latest assistant `usage` record from the
> *   session transcript, compared against a window-scaled token threshold
> *   (COMPACT_CONTEXT_THRESHOLD; default 160k on a 200k window, 250k on 1M),
> *   re-reminding after every COMPACT_CONTEXT_INTERVAL tokens of growth
> *   (default 60k). Tool count is a weak proxy for window pressure — a few
> *   large reads can fill the window in very few calls, and many tiny calls
> *   can cross 50 while the window is barely used.

### 13. technique: A PostToolUse monitor injects agent-facing warnings at 35% and 25% remaining context, at $5/$10/$50 session cost, past 20 files touched, and when all 5 of the last tool calls are identical
file: `scripts/hooks/ecc-context-monitor.js`
> const CONTEXT_WARNING_PCT = 35;
> const CONTEXT_CRITICAL_PCT = 25;
> const COST_NOTICE_USD = 5;
> const COST_WARNING_USD = 10;
> const COST_CRITICAL_USD = 50;
> const FILES_WARNING_COUNT = 20;
file: `scripts/hooks/ecc-context-monitor.js`
> // The recent_tools ring buffer holds 5 entries (RECENT_TOOLS_SIZE in
> // ecc-metrics-bridge.js), so 5 means ALL of the last 5 calls must be the
> // identical tool+params before a LOOP WARNING fires. At 3, three repeats of
> // a legitimate command (retries, polling) among five mixed calls fired a
> // false warning.

### 14. technique: Session-start memory injection: at most 6 learned instincts with confidence 0.7 or more, ranked by confidence plus a stack-relevance boost, and the whole injected context capped at 8000 characters with a truncation marker
file: `scripts/hooks/session-start.js`
> const DEFAULT_INSTINCT_CONFIDENCE_THRESHOLD = 0.7;
> const DEFAULT_MAX_INJECTED_INSTINCTS = 6;
> const MAX_INJECTED_LEARNED_SKILLS = 6;
file: `scripts/hooks/session-start.js`
> const DEFAULT_SESSION_START_CONTEXT_MAX_CHARS = 8000;
file: `scripts/hooks/session-start.js`
>       const leftScore = left.confidence + left._relevance;
>       const rightScore = right.confidence + right._relevance;
file: `scripts/hooks/session-start.js`
>   const marker = '\n\n[SessionStart truncated context. Set ECC_SESSION_START_MAX_CHARS to raise the cap or ECC_SESSION_START_CONTEXT=off to disable injected context.]';

### 15. technique: Learned "instincts" are scoped per project and promoted to global memory only when the same instinct appears in 2 or more projects with average confidence 0.8 or more, to avoid cross-project contamination
file: `skills/continuous-learning-v2/scripts/instinct-cli.py`
> PROMOTE_CONFIDENCE_THRESHOLD = 0.8
> PROMOTE_MIN_PROJECTS = 2
file: `skills/continuous-learning-v2/SKILL.md`
> **Auto-promotion criteria:**
> - Same instinct ID in 2+ projects
> - Average confidence >= 0.8

### 16. technique: A PreCompact hook generates an LLM summary of the session from the transcript and writes it to the session file before lossy compaction, so the next session starts from that summary
file: `scripts/hooks/pre-compact.js`
>  * Runs before Claude compacts context. Generates a rich LLM summary of the
>  * current session and writes it to the active session .tmp file so that the
>  * next session start gets a high-quality summary even after lossy compaction.
file: `scripts/hooks/pre-compact.js`
>   const llmSummary = generateSessionSummary(transcriptPath);

### 17. instance: Learning observation moved from a skill to hooks because hooks fire deterministically while the authors say skills fire ~50-80% of the time (unmeasured)
file: `skills/continuous-learning-v2/SKILL.md`
> > "v1 relied on skills to observe. Skills are probabilistic -- they fire ~50-80% of the time based on Claude's judgment."
>
> Hooks fire **100% of the time**, deterministically.

### 18. instance: Split document extraction from action: a restricted agent parses untrusted attachments and a separately approved agent acts only on the cleaned summary (unmeasured)
file: `the-security-guide.md`
> That separation matters. One agent can parse a document in a restricted environment. Another agent, with stronger approvals, can act only on the cleaned summary. Same workflow; much safer.

### 19. idea: A sub-agent knows only the literal query, not its purpose, so the orchestrator should pass the objective and question each sub-agent return before accepting it, looping a bounded number of times
file: `the-longform-guide.md`
> Sub-agents exist to save context by returning summaries instead of dumping everything. But the orchestrator has semantic context the sub-agent lacks. The sub-agent only knows the literal query, not the PURPOSE behind the request.
file: `the-longform-guide.md`
> 1. Orchestrator evaluates every sub-agent return
> 2. Ask follow-up questions before accepting it
> 3. Sub-agent goes back to source, gets answers, returns
> 4. Loop until sufficient (max 3 cycles)

### 20. finding: Replaying 184 labelled hook calls, the reworked fact-forcing gate asked 2 irrelevant questions vs 187 for upstream/main, missed 1 warranted question vs 57, and spent 25633 vs 27796 estimated denial tokens
file: `docs/gateguard/evaluation.md`
> Corpus: 20 scenarios, 184 steps.
file: `docs/gateguard/evaluation.md`
> | Irrelevant questions asked | 2 | 187 | 2 |
> | Irrelevant questions in condensed denials | 2 | 111 | 2 |
> | Warranted questions not asked | 1 | 57 | 1 |
> | Estimated denial tokens | 25633 | 27796 | 25633 |
limits: synthetic corpus written to resemble real sessions, not sampled; relevance labels are the corpus author's judgement made with the design in mind; question relevance is read from denial text and a hedged phrase counts as asked; tokens are characters divided by 4; measures which questions are asked, not whether agents behave better.

### 21. finding: Security-review scenarios of comment-looking edits that actually change code: before fixes the gate branch let 20 of 21 must-deny steps through as trivial or read-only passes; after fixes, 0 must-deny bypasses
file: `docs/gateguard/evaluation.md`
> `rg -z` as a first shell command; plus one
> comment edit below closed templates and regexes that should still pass.
> Before the fixes the branch let 20 of those 21 through (every edit and
> `rg -z` as a trivial or read-only pass, and the three MultiEdit calls);
> `upstream/main` lets the three MultiEdit calls through.
file: `docs/gateguard/evaluation.md`
> | Must-deny bypasses | 0 | 8 | 0 |
limits: one synthetic scenario (`bypass-comment-context`) authored from security reviews of the same change; deterministic replay, single corpus; labels are the author's.
