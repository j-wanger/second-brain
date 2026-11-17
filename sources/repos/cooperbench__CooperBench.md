---
repo: cooperbench__CooperBench
url: https://github.com/cooperbench/CooperBench
commit: 63b9d44d9f39a02fccf5bf0052db48a917a011fd
studied: 2026-11-16
files_read: [README.md, CLAUDE.md, CHANGELOG.md, docs/BENCHMARK_RESULTS.md, src/cooperbench/agents/mini_swe_agent_v2/connectors/messaging.py, src/cooperbench/agents/mini_swe_agent_v2/environments/modal.py, src/cooperbench/agents/mini_swe_agent_v2/agents/default.py, src/cooperbench/team_harness/prompt.py, src/cooperbench/team_harness/task_list.py, src/cooperbench/eval/sandbox.py]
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
