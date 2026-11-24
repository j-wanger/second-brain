---
repo: cooperbench__CooperBench
url: https://github.com/cooperbench/CooperBench
commit: 63b9d44d9f39a02fccf5bf0052db48a917a011fd
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, docs/BENCHMARK_RESULTS.md, src/cooperbench/agents/mini_swe_agent_v2/connectors/messaging.py, src/cooperbench/agents/mini_swe_agent_v2/environments/modal.py, src/cooperbench/agents/mini_swe_agent_v2/agents/default.py, src/cooperbench/team_harness/prompt.py, src/cooperbench/team_harness/task_list.py, src/cooperbench/eval/sandbox.py, docs/QWEN_LOCAL.md, scripts/gen_ablation_report.py, scripts/run_team_ablation.py, scripts/generate_core_subset.py, scripts/spec_audit_survey.py, scripts/spec_audit_status.py, scripts/check_gradeable.py, scripts/check_gold_conflicts.py, src/cooperbench/team_harness/__init__.py, src/cooperbench/team_harness/loop_refresh.py, src/cooperbench/team_harness/metrics.py, src/cooperbench/team_harness/protocol.py, src/cooperbench/team_harness/fs_mirror.py, src/cooperbench/team_harness/mcp_server.py, src/cooperbench/agents/claude_code/adapter.py, src/cooperbench/agents/_coop/prompt.py, src/cooperbench/agents/mini_swe_agent_v2/config/coop.yaml, src/cooperbench/agents/mini_swe_agent_v2/models/litellm_model.py, src/cooperbench/agents/mini_swe_agent_v2/models/utils/cache_control.py, src/cooperbench/agents/mini_swe_agent_v2/connectors/git.py, src/cooperbench/generation/prompt.py, src/cooperbench/runner/team.py, src/cooperbench/eval/evaluate.py, src/cooperbench/agents/swe_agent/agent/history_processors.py, src/cooperbench/agents/openhands_agent_sdk/openhands-tools/openhands/tools/tom_consult/definition.py, src/cooperbench/agents/openhands_agent_sdk/openhands-tools/openhands/tools/collaboration/messaging.py, dataset/README.md, dataset/SPEC_AUDIT.md, dataset/gold_conflict_report.json]
---
CooperBench is a benchmark and harness for multi-agent coding cooperation: two or more agents (solo, peer "coop" with Redis messaging and a shared git remote, or lead+members "team") each implement a feature in the same repo, and their patches are merged and graded by hidden per-feature tests. Its changelog is an unusually detailed, measured log of how harness defects and prompt wording shape multi-agent results.

## Items

### 1. finding: Two cooperating agents (GPT-5, Claude Sonnet 4.5) reach only 25% success, roughly 50% lower than a single agent doing both features; communication uses up to 20% of budget and cuts merge conflicts but not failures.
file: `README.md`
> 1. **Agents perform worse together than alone** — GPT-5 and Claude Sonnet 4.5 achieve only 25% success with two-agent cooperation, roughly 50% lower than when a single agent handles both tasks.
>
> 2. **Communication reduces conflicts but not failures** — Agents spend up to 20% of their budget on communication, reducing merge conflicts but not improving overall success.
limits: README summary of the paper (arXiv 2601.13295); sample size, trials and exact setup not stated in the repo; 652 tasks across 12 repositories is the benchmark size, not necessarily the evaluated set.

### 2. finding: On the 10-pair core subset in team mode, mini_swe_agent_v2 passed 6/10 ($13.37), openhands_sdk 4/10 ($31.90), claude_code 5/10 (~$8.5), codex 5/10; three tasks failed for every framework.
file: `docs/BENCHMARK_RESULTS.md`
> | `mini_swe_agent_v2` | **6 / 10** | $13.37 | 24m | `msa_team_core_v4` |
> | `openhands_sdk` | **4 / 10** | $31.90 | 16m | `oh_team_core` |
> | `claude_code` | **5 / 10** | ~$8.5 | 21m | `cc_team_core_v4` |
> | `codex` | **5 / 10** | $0* | 21m | `cx_team_core_v4` |
file: `docs/BENCHMARK_RESULTS.md`
> Three tasks (`dspy/8563`, `go_chi/27`, `react_hook_form/153`) failed
> for every framework — agents on those produced overlapping patches
limits: 10 pairs, one final run per framework; each framework paired with a different model (claude_code with claude-sonnet-4-5, others with gpt-5.5); codex cost shown as $0 because gpt-5.5 was missing from the pricing table; scores depend on the eval policy (see item 3).

### 3. finding: Harness bugs and eval policy, not the model, moved scores most: a flash_10 run scored 0/10 pairs mostly from mechanical losses, and claude_code and codex each went from 2/10 to 5/10 by re-evaluation alone with the lead-alone fallback.
file: `docs/BENCHMARK_RESULTS.md`
> Five reruns plus four re-evals were needed to land at these numbers
> — each surfaced and fixed a real bug.  Chronologically:
file: `docs/BENCHMARK_RESULTS.md`
> 12. **`cc_team_core_v4` (Docker, c=3, beefed lead prompt)** — 2/10
>     from the run, **5/10 after re-eval** with lead-alone fallback.
file: `CHANGELOG.md`
> `flash_10` run. That run scored 0/10 pairs and 6/20 features, and most of the losses were
> mechanical rather than the model failing to write code: three agents did the work and never
> got it counted.
limits: 10-pair subsets, single runs; authors say the stricter eval policy is the fairer one but the 2/10 to 5/10 jump comes from changing what is counted.

### 4. technique: Peer liveness by heartbeat: each agent refreshes a Redis `:alive` key with a 600s TTL every step, and a lapsed key means the peer is gone, so a killed agent is detected without its cooperation and reported distinctly from one that exited.
file: `src/cooperbench/agents/mini_swe_agent_v2/connectors/messaging.py`
>         `mark_exited` is self-reported, so it cannot fire when the sandbox is reclaimed --
>         the process is killed outright and no `finally` runs. The peer then waits forever on
>         someone who is already gone. A key that must be refreshed inverts that: silence is
>         the signal, so death needs no cooperation from the dead.
file: `src/cooperbench/agents/mini_swe_agent_v2/connectors/messaging.py`
> ALIVE_TTL = 600
file: `CHANGELOG.md`
>   peer "completed their work" — an agent told something untrue about the remote acts on it. A peer
>   that has not started yet is never mistaken for one that has died.

### 5. finding: Without exit detection, one agent issued 42 sleep commands totalling 91 minutes waiting on a dead peer; messages to departed peers were lost 31% of the time (16 sent / 11 delivered over 8 pairs) while the sender was told they succeeded.
file: `CHANGELOG.md`
>   peer then waited on someone who was never coming back: one agent issued 42 `sleep` commands
>   totalling 91 minutes, received zero exit notices, and outlived its own sandbox doing it. Because
file: `CHANGELOG.md`
>   read again: `MessagingConnector.send` queued into Redis and returned success unconditionally, with no liveness check. Measured over 8 `flash_10` pairs, **16 messages sent / 11 delivered (31% lost)**; in `pallets_click_task/2800/f1_f7` all 3 were lost — sent 35s after the peer's final turn. The sender was told `Message sent to agent2` (returncode 0) each time, and its own summary recorded *"Coordination with agent2 is ongoing … no expected conflicts"* immediately before submitting a patch that merge-conflicted. `send()` now returns `False` for a departed peer and the agent receives a non-zero result naming the cause and the recovery path, rather than a false success.
limits: 8 flash_10 pairs for the loss rate; the 91-minute case is a single observed trajectory.

### 6. finding: Blocking questions failed from low salience, not delivery: over 62 timeouts the peer held the message and took a median of 7 more actions without replying; longer timeouts rescue only 4/61 at 120s; the fix marks the message "BLOCKED" and is not correlated with pass rate (rho +0.25, p 0.31).
file: `CHANGELOG.md`
>   This targets a measured failure. Over 62 full 60s timeouts in two runs, the peer had already
>   exited in **0** cases and had never seen the message in **0** cases; in 58 of 62 it held the
>   message a median 2–12s into the window and then took a median of 7 more actions without
>   replying. Raising the timeout does not fix that: 23 of the 30 late replies only arrived after
>   the waiter unblocked and pinged again, so a clean counterfactual rescues 4/61 at 120s and
>   7/61 at infinity. The cost of the timeouts is ~63 agent-minutes per pair of runs, ~10% of
>   agent-alive time. Note it does **not** correlate with pass rate at this n (rho +0.25, p 0.31)
>   — this is a compute-efficiency fix, not a score fix.
file: `src/cooperbench/agents/mini_swe_agent_v2/agents/default.py`
>                         f" — {msg['from']} is BLOCKED waiting for your reply and cannot continue"
>                         f" until you answer. Reply with send_message before your next command."
limits: two runs; authors state it is a compute-efficiency fix with no measured score effect at this n.

### 7. finding: A prompt that called the shared git remote read-only disabled the channel: 117 trajectories over three runs showed 292 `git fetch team` and 0 `git push team`, although the remote accepted writes.
file: `CHANGELOG.md`
>   Measured across **117 trajectories in three `flash_10` runs: 292 `git fetch team` and 0 `git push team`.** Every one of those fetches returned the untouched baseline, because 0.0.22 only publishes an agent's patch at exit — by which point the peer can no longer act on it. Agents were following their instructions exactly; the instructions disabled the channel.
limits: three flash_10 runs, one agent framework (mini_swe_agent_v2 coop config); no before/after pass rate stated.

### 8. technique: Every sandbox command runs with stdin closed and under a 300s per-command `timeout`, and a killed command returns an explicit message instead of empty output; three stdin-blocked calls had consumed 3553s, 2353s and 2200s in one 27-pair run.
file: `src/cooperbench/agents/mini_swe_agent_v2/environments/modal.py`
>                     f"{_TOOLCHAIN_PATH} exec < /dev/null; cd {cwd} && {command}",
file: `src/cooperbench/agents/mini_swe_agent_v2/environments/modal.py`
>                     output += f"\n[cooperbench] command killed after {limit}s. Re-run it in a form that terminates."
file: `src/cooperbench/agents/mini_swe_agent_v2/environments/modal.py`
>     command_timeout: int = 300  # per command; longest real one observed is ~104s (npm test)
file: `CHANGELOG.md`
>   accident routinely. Measured over one 27-pair run: three such calls consumed 3553s, 2353s
>   and 2200s, i.e. 2.25 hours, against a p50 tool call of 0.4s. This is what put the tail of

### 9. technique: Episode end is refused when the agent has uncommitted or unpushed work and no PR: it is given the exact submit commands and continues, capped at 2 nudges; motivated by one agent ending after 943 steps with nothing published.
file: `src/cooperbench/agents/mini_swe_agent_v2/agents/default.py`
>         complete", fire the sentinel -- and have published nothing. Grading sees an empty
>         patch, indistinguishable from an agent that never wrote any code. Measured: one agent
>         did this after 943 steps of real work.
file: `src/cooperbench/agents/mini_swe_agent_v2/agents/default.py`
>     MAX_SUBMIT_NUDGES = 2

### 10. technique: Team grading policy is identical → naive git merge → lead's patch alone; union merge and member fallback were dropped because they reward lucky non-overlap rather than integration.
file: `src/cooperbench/eval/sandbox.py`
>         # Step 2: Try naive merge.  No union fallback — union resolves
file: `CHANGELOG.md`
> - **Eval `test_merged` policy: `identical → naive → lead-when-naive-conflicts`**.  The previous chain tried `identical → naive → union → solo-fallback`; both `union` and the member-fallback were dropped.  Rationale: union merge concatenates conflicting hunks, which usually produces syntactically broken code and rewards lucky non-overlap rather than real coordination.  The lead is the team's designated integrator; if naive merge conflicts, the lead's `patch.txt` alone is the team's deliverable, and it must pass both feature suites unaided.  Member fallback removed for the same reason — if the lead didn't integrate, the team's coordination failed regardless of what the member produced.  Surfaced in `eval.json` as `merge.strategy = "solo-agent1"` when the lead-alone path succeeded.

### 11. technique: Team lead prompt opens with a hard rule that integration is the job, requires a PLAN.md dividing file regions, and a five-item pre-submit checklist; added because Claude and Codex leads consistently exited after their own feature.
file: `src/cooperbench/team_harness/prompt.py`
> ### The integration step is the WHOLE point of your job — DO NOT SKIP IT
file: `src/cooperbench/team_harness/prompt.py`
> You may submit ONLY after **all five** of these are true:
file: `CHANGELOG.md`
> - **Stronger team-mode lead prompt** — `_team/prompt.py::_lead_block` previously buried the integration step at the bottom of a long workflow list, and Claude/Codex consistently exited after their own feature without ever reading `/workspace/shared/<agent>.patch`.  Replaced with an opening hard-rule ("the integration step is the WHOLE point of your job — DO NOT SKIP IT") and a 5-point pre-submission checklist (tasks done → member patches present → patches applied → tree compiles → both features visible in `git diff`).  Also asks the lead to drop a `PLAN.md` upfront that divides the file regions per feature.  Member block now opens with "stay in your lane" and points at that plan.

### 12. technique: Agent-written test files in any language are stripped from the graded patch, since they collide with hidden test patches and make `git apply` reject the whole patch; the Python-only rule had killed 3 of 4 runs on go_chi/26.
file: `src/cooperbench/eval/sandbox.py`
> # A test file the agent wrote must never reach the graded patch: it collides with the hidden
> # tests.patch and `git apply` then rejects the WHOLE patch, failing both features for a reason
> # unrelated to their code. The previous rule only knew Python (`_test.py`), so `metrics_test.go`
> # survived — which is what actually killed 3 of 4 runs on go_chi/26, not the merge.

### 13. finding: Environment defects act as silent model discriminators: with cargo missing from PATH, one model (the 27B) wrote Rust for the whole task without ever compiling, while a model that searched for cargo recovered.
file: `CHANGELOG.md`
>   which `sb.exec` does not inherit, so anything outside `/usr/bin` was invisible. On `typst`
>   (`rust:1.80-slim`) `cargo check` returned `cargo: command not found` while
>   `/usr/local/cargo/bin/cargo` worked fine. This is a silent discriminator rather than a nuisance:
>   the 27B hit it, ran `which rustc rustup cargo`, got nothing, and then wrote Rust for the entire
>   task **without ever compiling** — which is why that pair produced a byte-identical patch that
>   still failed to build with `E0277` and ran zero tests. A model that happened to try
>   `find / -name cargo` recovered and got real compiler output. Cargo, Go and local bins are now
limits: anecdotal, single pair; models not fully named.

### 14. finding: 24 of 199 benchmark features were not gradeable (tests did not fail on base or pass on gold), none findable by reading specs; one feature passed 6/6 on an untouched tree.
file: `CHANGELOG.md`
> - **All 199 features are now gradeable.** The property the benchmark rests on — a feature's tests
>   must FAIL on the base commit and PASS with its gold patch — did not hold for 24 of them, and
>   none were findable by reading the specs: 12 had a `runner.sh` that never invoked the feature's
>   own tests, 8 broke on dependency drift, 5 carried feature 1's expectations in every test patch,
>   2 had tests that did not discriminate, 1 had overlapping hunks. `pallets_jinja/1621` f5 passed
>   6/6 on an untouched tree, so it scored for any submission at all. No `feature.patch` was
limits: 199 features checked by sweep; a later entry found 19 more features in 5 tasks failing against combined.patch.

### 15. idea: Task sandboxes built with `git clone` plus `git checkout <sha>` leak the future upstream implementation through remote refs, tags and branches; benchmark setup must purge them from the object database.
file: `CHANGELOG.md`
> - **Coop agents could read the entire upstream history, including the commits that came after the task commit.** A task image runs `git clone <upstream> && git checkout <task-sha>`, which leaves every later commit reachable through `refs/remotes/origin/*`, tags, and the local branch the clone left at the tip — `git checkout <sha>` only detaches HEAD, it does not move that branch. For any task derived from a real pull request, `git log --all -p` could therefore show the upstream implementation of the feature the agent was being asked to write. Setup now removes the remote, deletes remote refs, tags and leftover local branches, expires the reflog and prunes, so those objects are gone from the object database rather than merely unreferenced (verified with `git cat-file -e`). History *before* the task commit is kept — that is ordinary context, and `git log` still works.

### 16. finding: Forcing non-streaming upstream through the proxy fixed tool-call stream desync for claude_code on vLLM-served Qwen3.5-9B: 4/6 agents submitted with 8 errors before, 8/8 with 0 errors after.
file: `CHANGELOG.md`
>   `content_block_start` → `content_block_delta` → `content_block_stop` ordering) to claude-code. Empirically on Qwen3.5-9B at 128k against a 4-pair dspy_task batch: 4/6 agents Submitted with 8 occurrences of `Content block not found` (streaming upstream) → **8/8 Submitted with 0 errors** (non-streaming upstream); patch sizes 30/102/72/76/70/48/186/47 lines, real multi-turn iteration (up to 35 steps). Confirmed end-to-end through the auto-proxy with a fresh `cooperbench run --openai-base-url ...`: 0 errors, both agents produced sensible diffs. Tracking upstream as [vllm-project/vllm#39056](https://github.com/vllm-project/vllm/issues/39056).
limits: 4-pair batch, one model (Qwen3.5-9B, vLLM 0.19.0); the proxy was later removed in 0.0.18 in favour of vLLM's native Messages API.

### 17. finding: One-feature-off team-harness ablation (codex, gpt-5.5, 50 pairs): removing the shared scratchpad cost 16 passes and the task list 11, while mcp and auto_refresh cost 1 each and removing the typed protocol gained 4; messaging-only coop (26%) was worst, below coop+git (56%) and team (62%).
file: `scripts/gen_ablation_report.py`
>   <li><strong>Code-sharing is the load-bearing mechanism.</strong> The two features that
>     let agents see each other's work — <code>scratchpad</code> (−16) and
>     <code>task_list</code> (−11) — account for nearly all of team mode's value. Remove
>     either and team drops <em>below solo</em>: two uncoordinated agents are worse than one.</li>
>   <li><strong>mcp, auto_refresh, protocol have no positive effect</strong> for codex.
>     mcp and auto_refresh land within noise of baseline (−1 each); protocol-off actually
>     scored <em>higher</em> (+4), suggesting the typed request/respond verbs add mild
file: `scripts/gen_ablation_report.py`
>     coop+git (git remote) reaches 56% and team (scratchpad+task_list) reaches 62% — both
>     far above messaging-only coop (26%), which is the worst configuration of all, below solo.</li>
file: `scripts/gen_ablation_report.py`
>   <strong>Caveats.</strong> Single seed, n=50, codex/gpt-5.5 only. Effective discriminating
>   n is smaller than 50 — many pairs pass or fail regardless of coordination. Costs/model
limits: single seed, n=50 flash pairs, codex/gpt-5.5 only; authors say effective discriminating n is smaller than 50; team used the scratchpad not git, so team vs coop+git compares two sharing substrates; the numbers are prose hardcoded in the report generator, the generated HTML and run logs are not in the repo.

### 18. technique: Coordination features are built as independent toggles and measured by a marginal-effect design: an all-on baseline plus one run per feature switched off, about 1/5 the cost of the full 2^5 matrix, at the price of not estimating interactions.
file: `scripts/run_team_ablation.py`
>     # Marginal-effect design: baseline (all 5 on) + 5 one-feature-off
>     # configs (4 on, 1 off).  Answers "what is each feature's marginal
>     # contribution to pass rate" for ~1/5 the cost of the full 2^5
>     # interaction matrix.  Interaction effects (e.g. "task_list and
>     # scratchpad together") are not estimable from this design.
file: `src/cooperbench/team_harness/__init__.py`
> Five independently-toggleable coordination mechanisms, designed so an
> ablation study can switch each one off and measure its contribution:

### 19. technique: For agent loops the harness owns, a terse summary of the shared task list (status counts, then one line per task with the viewer's own marked) is prepended as a user message before every LLM call; any Redis failure returns None and skips the injection.
file: `src/cooperbench/team_harness/loop_refresh.py`
> just before each LLM call, the adapter calls ``poll_team_state()``,
> gets back a short summary string, and prepends it as a user-role
> message.  The LLM sees the live state of the shared list without
> needing to remember to call ``coop-task-list``.
file: `src/cooperbench/team_harness/loop_refresh.py`
>     The format is intentionally terse: the LLM will see this before
>     every step, so we don't want to burn tokens on a verbose table.

### 20. technique: For opaque CLI agents whose loop cannot be injected into, inbox delivery is exposed as an MCP tool that blocks server-side (Redis BLPOP, 100 to 30000 ms) so waiting for a peer becomes an idle tool call instead of a busy loop.
file: `src/cooperbench/team_harness/mcp_server.py`
> The CLI adapters (Claude Code, Codex) run an opaque LLM loop, so we
> can't auto-inject inbox messages between turns the way the Python-loop
> adapters do.  The least-bad alternative is to give them a tool that
> *blocks server-side* until a message arrives — i.e. ``BLPOP`` on the
> Redis inbox — so "watch the inbox" becomes a natural idle behavior
> rather than a busy-loop on ``coop-recv`` returning empty.
file: `src/cooperbench/team_harness/mcp_server.py`
>                                 "minimum": 100,
>                                 "maximum": 30000,

### 21. technique: A per-model profile for small-context self-hosted models strips most built-in tool schemas (tasks, cron, web, plan mode) from the coding CLI and caps file reads at 4000 tokens (stock 25000), MCP output at 2000 and responses at 4096; with a custom endpoint it also disables an attribution header that invalidates the KV cache (~90% slowdown).
file: `src/cooperbench/agents/claude_code/adapter.py`
>     "qwen": {
>         "max_output_tokens": 4096,
>         "file_read_max_tokens": 4000,
>         "mcp_max_output_tokens": 2000,
>         "disallowed_tools": SMALL_CONTEXT_DISALLOWED_TOOLS,
file: `src/cooperbench/agents/claude_code/adapter.py`
>     ``CLAUDE_CODE_ATTRIBUTION_HEADER=0`` when an endpoint override is in
>     play — that header invalidates the KV cache on llama.cpp / vLLM
>     backends (~90% slowdown) and is meaningless off real Anthropic.
file: `src/cooperbench/agents/claude_code/adapter.py`
>     - ``file_read_max_tokens``: caps the Read tool's per-file output
>       (default 25000 alone eats most of a small-context window).
file: `docs/QWEN_LOCAL.md`
>   is also how the adapter's `_MODEL_PROFILES` picks the small-context
>   profile (tighter Read/MCP budgets + stripped tool surface).

### 22. finding: Generic compaction summaries lost the file contents agents had read, so they re-explored and 91% (63/72 sampled) hit the 100-step limit; a structured summary template with verbatim file:line quoting raised re-explore coverage from 40% to 57% on a 9-segment replay.
file: `CHANGELOG.md`
>   generic summaries that lost the file contents agents had already
>   read.  After compaction the agent would re-cat/grep the same files,
>   hit the 100-step limit, and fail to submit — in one full coop run,
>   91% of agents (63/72 sampled trajectories) hit `LimitsExceeded` with
>   mean ~99 of 100 steps used.  Two targeted changes: (1) `summarize_context`
file: `CHANGELOG.md`
>   with `file:line` citations, and includes an anti-hallucination guard
>   for line counts.  Measured on an A/B replay of 9 real solver segments,
>   coverage of post-compaction re-explores went from 40% to 57% on a
>   heuristic file+symbol scorer.
limits: one coop run for the 91% figure; the fix was measured by replaying 9 solver segments with a heuristic file+symbol scorer, not by a rerun pass rate.

### 23. technique: Compaction fires when the last prompt reached 28000 tokens, keeps system prompt, task and the last 2 assistant turns verbatim, and summarizes the rest by sending the prior turns as one tagged transcript inside a single user message so the summarizer acts as an outside observer, not the next assistant turn.
file: `src/cooperbench/agents/mini_swe_agent_v2/agents/default.py`
>     compaction_token_trigger: int = 28000
>     """Compact when prompt token count exceeds this threshold."""
>     compaction_keep_recent_turns: int = 2
file: `src/cooperbench/agents/mini_swe_agent_v2/models/litellm_model.py`
>         The prior conversation is serialized into a single user message as a
>         transcript (rather than passed as turn-wise messages). This frames the
>         model as an outside observer producing a summary, preventing mode
>         contamination where the model continues the conversation as the next
>         assistant turn.
file: `src/cooperbench/agents/mini_swe_agent_v2/agents/default.py`
>         "Cite only what actually appears in the transcript. Do NOT invent line "
>         "counts, file sizes, line numbers, or file contents you did not see. "

### 24. idea: Trajectories meant for token-level training should record the exact token IDs the inference server used at request time, because re-tokenizing afterwards is not equivalent: BPE is non-injective, tool-call serialization differs, and after compaction the prompt a turn saw no longer exists.
file: `src/cooperbench/agents/mini_swe_agent_v2/models/litellm_model.py`
>     This exists for token-level training (distillation, TITO-style SFT), where re-tokenizing a
>     trajectory afterwards is not equivalent: BPE is non-injective, tool-call serialization can
>     differ between inference and training, and under context compaction the prompt a turn
>     actually saw no longer exists in the final message list. Capturing at request time makes
>     the training input identical to what the model saw, by construction.

### 25. technique: Long command output in the agent's observation is cut to the first and last 5000 characters with an elided-character count and a warning once it reaches 10000 characters.
file: `src/cooperbench/agents/mini_swe_agent_v2/config/coop.yaml`
>     {%- if output.output | length < 10000 -%}
file: `src/cooperbench/agents/mini_swe_agent_v2/config/coop.yaml`
>       "output_head": {{ output.output[:5000] | tojson }},
>       "output_tail": {{ output.output[-5000:] | tojson }},
>       "elided_chars": {{ output.output | length - 10000 }},
>       "warning": "Output too long."

### 26. finding: Gold patches for two features carved from one pull request conflict under git merge for 499 of 652 pairs (76.5%); the benchmark treats this as the coordination it measures, with combined.patch as the resolved oracle.
file: `dataset/gold_conflict_report.json`
>     "total_pairs": 652,
>     "conflicts": 499,
>     "clean_merges": 153,
>     "errors": 0,
>     "conflict_rate": "76.5%",
file: `dataset/README.md`
> **Gold patches for two different features are not meant to be merged.** They were carved out of the same PR and edit the same files, so `git merge` of `feature1.patch` and `feature2.patch` conflicts for 499 of the 652 pairs (see `gold_conflict_report.json`). That is the coordination challenge the benchmark measures, not a defect: two agents each implementing one feature must produce patches that *do* merge. The resolved oracle for any pair is `combined.patch` — it contains both features and passes both test suites.
limits: a naive git merge check of gold patches, one sweep; says nothing about agent patches.

### 27. idea: Audit each task spec by asking whether a perfect reasoner given only the spec and the repo could derive every hidden assertion; state arbitrary choices (names, literal messages) as contracts, leave derivable ones alone, and reject any wording that could only be written after seeing the reference.
file: `dataset/SPEC_AUDIT.md`
> > Could a supremely intelligent LLM, given **only** `feature.md` and the repository — no
> > `tests.patch`, no `feature.patch` — arrive at every behaviour the hidden tests assert?
file: `dataset/SPEC_AUDIT.md`
> A statement leaks if it could not have been written **without having seen the reference
> implementation**. Contracts describe observable behaviour at a public boundary — names, messages,
> accepted inputs, ordering guarantees. Leaks name internal mechanisms, point at which call will
> raise, or say where the bug will be.
file: `dataset/SPEC_AUDIT.md`
> Prefer amending `feature.md` where both are available: deleting an assertion shrinks what the
> benchmark measures, whereas stating the requirement keeps the coverage and makes it winnable.

### 28. finding: The spec audit of all 199 features left 164 unchanged, amended 23 specs and 12 test patches; defects clustered by language: Go specs named no identifiers, and in Rust 7 of 10 features needed exact diagnostic text because the harness compares it verbatim.
file: `dataset/SPEC_AUDIT.md`
> ## Status — 199/199 features audited
>
> `OK` 164 · `SPEC` 23 · `TEST` 12
file: `dataset/SPEC_AUDIT.md`
> - **Go tasks are the worst** for unnamed API. Three of the four `go_chi` features that needed
>   amendment described behaviour in prose and named no identifier, and in one case the repo's own
>   vocabulary (`URLParams`) actively misleads toward the wrong name.
> - **Rust (typst) is the worst for messages**, because its harness compares diagnostics verbatim —
>   7 of 10 features there needed the exact text.
file: `scripts/spec_audit_survey.py`
> Everything here is a *candidate*, never a verdict — the judgement is manual, and roughly half of
> what this flags turns out to be derivable on inspection.
limits: verdicts are manual judgements by the audit author; the "Shape of the corpus" section of the same file says 174 of 199 needed nothing, which differs from the status count of 164.

### 29. technique: The 10-pair core subset is drawn by stratified sampling: slots allocated to repos in proportion to their pair counts by largest remainder, a floor of one slot per primary language, and pairs spread across tasks with seed 42, so its pass rate should track the full set without any eval data.
file: `scripts/generate_core_subset.py`
> The goal is a small core set whose composition mirrors the full dataset's
> shape (repo distribution + language coverage), so its pass-rate roughly
> tracks the overall dataset pass-rate without any per-task eval data.
file: `scripts/generate_core_subset.py`
>   - Allocate the 10 slots across repos using largest-remainder proportional
>     allocation, with a floor of 1 slot per primary language (Python, Go,
>     Rust, JS/TS) so each language is represented.
>   - Within each selected repo, sample pairs uniformly at random (seed=42),

### 30. technique: The shared task list stays in Redis as the only writable source of truth, and is mirrored read-only into a directory of one JSON file per task plus an index and audit log, each written via temp file and rename, so agents can inspect it with ls and cat.
file: `src/cooperbench/team_harness/fs_mirror.py`
> Mirrors the CC team primitive of "tasks as on-disk files agents can
> ``ls`` and ``cat``" without giving up the atomicity Redis gives us.
> The mirror is the read-only projection; Redis remains the source of
> truth and the only thing that accepts writes.

### 31. finding: Dropped a situational-awareness cooperation prompt for an explicit numbered workflow (plan, coordinate, summarize) after A/B testing showed better coordination and lower cost (the case to avoid)
file: `CHANGELOG.md`
> - **Improved cooperation prompt** - Replaced situational-awareness prompt with explicit numbered workflow (plan → coordinate → summarize) after A/B testing showed better coordination and lower cost
limits: none stated (no sample size, metric values or models given for the A/B test)

### 32. finding: In CooperBench core-subset team runs on Docker, concurrency 10 had member agents hit the 120 s docker run startup timeout (20 parallel container creations); at concurrency 3 that timeout was avoided
file: `docs/BENCHMARK_RESULTS.md`
> 5. **`cx_team_core` (Docker, c=10)** — 0/10.  Member agents hit the
>    120 s `docker run` startup timeout because team mode pairs codex's
>    lead with msa's docker env, and 20 parallel container creations
>    were too many.
file: `docs/BENCHMARK_RESULTS.md`
> 7. **`cx_team_core_v3` (Docker, c=3)** — 2/10.  Concurrency low enough
>    to avoid the docker-run timeout; failures were all merge-conflict
>    union-strategy artifacts.
file: `docs/BENCHMARK_RESULTS.md`
> 9. **`cc_team_core` (Docker, c=10)** — 2/10.  Same docker-startup
>    issue as codex (2 tasks died at container creation), but milder
>    because cc only spawns one container per agent.
limits: 10-pair core subset, one run per configuration; the c=3 runs also changed other things, so it is not a clean concurrency ablation. Store has core-numbers-took-five-reruns from the same doc, but on rerun count, not the concurrency limit.
decision: harness-engineering/8 (supports): Agents in flight exceeded a shared host constraint (container startup), and lowering the cap removed that failure.
