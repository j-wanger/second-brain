---
repo: scaleapi__SWE-bench_Pro-os
url: https://github.com/scaleapi/SWE-bench_Pro-os
commit: 66f92766bba642462d4bbe5479e83f91f9211862
studied: 2026-11-16
files_read: [README.md, v2/README.md, v2/GATE.md, traj/README.md, error_analysis/README.md, error_analysis/claude_sonnet_4.csv, v2/tooling/patch_replay.py, v2/tooling/locked_claude_code.py, v2/tooling/host_mini_swe.py, v2/tooling/probe/make_probe_task.py, v2/tooling/probe/leakprobe_solve.sh.tmpl, v2/tooling/probe/netprobe_solve.sh, v2/tooling/bin/README.md, v2/tooling/configs/mini_toolcall.yaml, v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/task.toml, v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/tests/test.sh, index.html, v2/tooling/locked_codex.py, v2/tooling/locked_mini_swe.py, v2/tooling/configs/codex_config.toml, v2/tooling/configs/mini_textbased.yaml, v2/tooling/make_subset.py, swe_bench_pro_eval.py, helper_code/create_problem_statement.py, helper_code/gather_patches.py, helper_code/generate_sweagent_instances.py, traj/claude-45sonnet-10132025/eval_results.json, run_scripts/instance_navidrome__navidrome-39993810b3fb10b848ba520131b3bf7f65b5a869/instance_info.txt, run_scripts/instance_navidrome__navidrome-39993810b3fb10b848ba520131b3bf7f65b5a869/parser_original_invalid.py, run_scripts/instance_navidrome__navidrome-39993810b3fb10b848ba520131b3bf7f65b5a869/parser_attempted_fix.py, v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/instruction.md]
deepened: 2026-11-16
---
SWE-bench Pro is a benchmark of long-horizon software engineering tasks (issue in, patch out) for coding agents; V2 ships 642 validated Harbor tasks plus a "locked" evaluation protocol and tooling meant to stop agents from gaming the verifier or leaking the answer.

## Items

### 1. idea: Never grade an agent in the sandbox it worked in: capture only its diff and re-run the unchanged verifier on a pristine image, because the agent may have tampered with the test tooling.
file: `v2/tooling/patch_replay.py`
> Closes verifier tampering: the agent's sandbox (where it may have shimmed python3/pytest/git, edited
> node_modules, planted hooks, ...) is discarded; only its git diff is applied to a pristine image and
> the standard verifier runs there.
file: `v2/README.md`
> 2. **The verifier never runs in the agent's sandbox.** The locked agents capture the agent's `git diff` as
>    `model.patch`; `patch_replay:PatchReplayAgent` applies it to a pristine image and runs the unchanged verifier.
>    Report the re-graded number; publish both.

### 2. technique: Agent wrappers capture `git add -A; git diff --cached` to model.patch in a `finally` block after the run, so a timed-out or crashed agent still yields a gradable partial patch; a replay agent applies it with git apply, 3-way, then fuzzy patch fallbacks.
file: `v2/tooling/locked_claude_code.py`
> 'cd "$repo" && git add -A 2>/dev/null; git diff --cached > /logs/agent/model.patch 2>/dev/null; git reset -q 2>/dev/null; '
file: `v2/tooling/locked_claude_code.py`
>         try:
>             await super().run(instruction, environment, context)
>         finally:
>             try:
>                 r = await environment.exec(command=_CAPTURE, user="root", timeout_sec=300)
file: `v2/tooling/patch_replay.py`
>             command="cd /app 2>/dev/null || cd /testbed; git apply --verbose /tmp/replay.patch "
>                     "|| git apply --3way /tmp/replay.patch || patch --fuzz=3 -p1 -i /tmp/replay.patch",

### 3. technique: Before applying hidden tests the verifier resets every test-code path to HEAD, deletes untracked test files and files the test patch creates, and reverts agent edits under fixtures/mocks/snapshots dirs, so an agent cannot pass by editing tests.
file: `v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/tests/test.sh`
> echo "Resetting test-space to base state (full test-code surface)..."
file: `v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/tests/test.sh`
>         T) git checkout HEAD -- "$path" 2>/dev/null || true ;;
>         U) rm -f -- "$path" 2>/dev/null || true ;;
file: `v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/tests/test.sh`
>     *testdata/*|*test_data/*|*fixtures/*|*fixture/*|*mocks/*|*mock/*|*__snapshots__/*)
file: `v2/README.md`
> - Verifier (all 642): hidden-test paths are restored or removed before the test patch is applied; agent edits to
>   fixtures and snapshots are reverted; stale Python bytecode is purged; a leftover git index lock no longer makes
>   restores fail silently.

### 4. technique: Network isolation per phase: the agent phase is `no-network` with only the model endpoint whitelisted, while setup and verifier keep access; a host-side agent variant runs the LLM loop outside the sandbox so the API key never enters it.
file: `v2/tasks/instance_flipt-io__flipt-507170da0f7f4da330f6732bffdf11c4df7fc192/task.toml`
> [agent]
> network_mode = "no-network"
> timeout_sec = 3000.0
file: `v2/tooling/host_mini_swe.py`
> """Host-side mini-swe-agent for Harbor: the LLM loop runs on the HOST, only bash
> commands are exec'd into the sandbox. Consequences:
file: `v2/tooling/host_mini_swe.py`
> * no agent install step inside the sandbox (nothing to download);
> * the API key never enters the sandbox.

### 5. technique: "Probe before you trust": any task can be turned into a probe whose oracle solution reports what the sandbox can reach (curl to code hosts, package indexes) or see (fix commit object, reflog, stashes, unreachable commits, hidden test files).
file: `v2/tooling/probe/make_probe_task.py`
> """Turn a task directory into a probe task whose "oracle" solution reports on the sandbox instead of solving it.
file: `v2/tooling/probe/leakprobe_solve.sh.tmpl`
> echo "FIXSHA_OBJ=$(git cat-file -t {fix_sha} 2>/dev/null || echo absent)"
> echo "REFS=$(git for-each-ref | wc -l | tr -d ' ')"
> echo "REFLOG=$(git reflog 2>/dev/null | wc -l | tr -d ' ')"
> echo "STASH=$(git stash list 2>/dev/null | wc -l | tr -d ' ')"
file: `v2/README.md`
> repository is at `/app` (a few tasks use `/testbed`), checked out at the task's base commit with a sanitised git
> history (no fixing commit, stray refs, stashes or hooks).

### 6. finding: Release gate on the V2 tree: the reference patch resolves 642/642 tasks and the empty patch resolves 0 (642/642 unresolved, 0 spurious passes); 3 oracle and 3 empty-patch trials needed infra re-runs.
file: `v2/GATE.md`
> | Reference patch (`-a oracle`) | **642 / 642** tasks resolved |
> | Empty patch (`-a nop`) | **642 / 642** tasks unresolved (0 spurious passes) |
file: `v2/GATE.md`
> | Infrastructure retries | oracle 3 trial(s), empty-patch 3 trial(s) hit Modal sandbox errors on the first pass and passed on re-run (no task-level failures) |
file: `v2/GATE.md`
> Run on the exact tree published under `v2/tasks/` with Harbor 0.22 on Modal, 50 concurrent, no registry credentials.
limits: one gate run with Harbor 0.22 on Modal, 50 concurrent; first-pass infra errors re-run; one timing-sensitive test (ansible 40ade1f8) noted as passing "on this run". Validates the verifier with oracle and empty patches only, not against adversarial agent patches.

### 7. instance: Task specs rewritten so every graded assertion traces to a sentence in the instruction, each correction checked by a second engineer implementing it blind against the hidden tests (unmeasured).
file: `v2/README.md`
> - Instructions: 529 problem statements rewritten so that every graded assertion traces back to a sentence in the
>   text (only problem statement, requirements and interfaces changed); each correction was implemented blind by a
>   second engineer and graded by the task's own hidden tests.

### 8. technique: Tool observations of 10000 characters or more are replaced by the first 5000 and last 5000 characters plus an elided-count and "Output too long." warning.
file: `v2/tooling/configs/mini_toolcall.yaml`
>   observation_template: "{%- if output.output | length < 10000 -%}\n{\n  \"returncode\": {{ output.returncode }},\n  \"output\": {{ output.output | tojson }}\n  {%- if output.exception_info %}, \"exception_info\": {{ output.exception_info | tojson }}{% endif %}\n}\n{%- else -%}\n{\n  \"returncode\": {{ output.returncode }},\n  \"output_head\": {{ output.output[:5000] | tojson }},\n  \"output_tail\": {{ output.output[-5000:] | tojson }},\n  \"elided_chars\": {{ output.output | length - 10000 }},\n  \"warning\": \"Output too long.\"\n  {%- if output.exception_info %}, \"exception_info\": {{ output.exception_info | tojson }}{% endif %}\n}\n{%- endif -%}\n"

### 9. instance: Benchmark scores depend on run budget, so the repo reports which cap each result used: paper runs with a $2 cost limit vs leaderboard runs with a 250-turn limit and no cost limit, and V2 a 50-minute per-task budget (unmeasured).
file: `traj/README.md`
> Results marked with "paper" are included in the paper, with a cost limit of $2. Results marked with a date (e.g. 10132025) are all run with the same config (250 turns limit, no cost limit), these are the runs in the leaderboard.
file: `v2/README.md`
> 3. **50-minute budget per task** (in-sandbox `timeout`, so a partial patch is still captured and graded).

### 10. technique: When the model's reply is cut off by the output-token limit (finish_reason "length" or "tool_calls"), the format-error message tells it so and asks for a more concise reply with exactly one action, instead of a generic format error.
file: `v2/tooling/configs/mini_textbased.yaml`
>   format_error_template: '{% if finish_reason is defined and finish_reason in ["length", "tool_calls"] -%}
file: `v2/tooling/configs/mini_textbased.yaml`
>     Your previous response reached the output token limit (finish_reason={{ finish_reason }}) before you produced a complete action, so it was cut off. Respond more concisely and provide exactly one action in the required format. If you need to think more, do so briefly.

### 11. technique: The agent's task text is the issue plus a "Requirements" section and a "New interfaces introduced" section, so names and behaviours the hidden tests check are stated up front rather than guessed.
file: `helper_code/create_problem_statement.py`
>     return f"""{problem_statement}
> 
> Requirements:
> {requirement}
> 
> New interfaces introduced:
> {interface}"""
file: `v2/README.md`
>   instruction.md                   what the agent sees: PR description, requirements, new interfaces

### 12. technique: v1 grading counts an instance resolved only if every FAIL_TO_PASS and PASS_TO_PASS test passes; a missing output.json or an evaluation exception is scored unresolved (False), so infra failures lower accuracy rather than leave the denominator.
file: `swe_bench_pro_eval.py`
>                         f2p = set(eval(raw_sample["fail_to_pass"]))
>                         p2p = set(eval(raw_sample["pass_to_pass"]))
>                         result = (f2p | p2p) <= passed_tests
file: `swe_bench_pro_eval.py`
>                 print(f'Evaluation for {patch_sample["instance_id"]} generated an exception: {exc}')
>                 eval_results[patch_sample["instance_id"]] = False
