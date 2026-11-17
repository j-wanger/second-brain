---
repo: MSR-Orchard__Self-HPO
url: https://github.com/MSR-Orchard/Self-HPO
commit: 3c3d0bd93a8a5a72399c855783460b141ea27d49
studied: 2026-11-16
files_read: [README.md, scripts/h_step/propose_prompt.tmpl, scripts/h_step/run_h_step.sh, scripts/h_step/fire_gate.py, scripts/h_step/record_result.py, scripts/h_step/parent_check.py, scripts/h_step/build_experience.py, scripts/h_step/build_search_set.py, scripts/h_step/strip_thinking_hook.py, harnesses/hpo/agent.py, harnesses/self-hpo/agent.py, harnesses/self-hpo/config.yaml]
---
Research code for Self-HPO: alternating harness search (an LLM proposes one new harness mechanism per candidate, evaluated on a search set) and RL policy training for a mini-swe-agent coding agent, where in Self-HPO the policy itself proposes the harness changes.

## Items

### 1. finding: Qwen3.5-35B-A3B averaged 57.8% across SWE-Verified/Multi/Pro with the seed harness; HPO (Opus 4.8 proposes harness) reached 66.3, Self-HPO (policy proposes) 64.8.
file: `README.md`
> | Base | [`Qwen3.5-35B-A3B`](https://huggingface.co/Qwen/Qwen3.5-35B-A3B) | [`seed`](https://github.com/MSR-Orchard/Self-HPO/tree/main/harnesses/seed) | 61.0 | 54.2 | 58.3 | 57.8 |
> | HPO | [`HPO-Qwen3.5-35B-A3B`](https://huggingface.co/self-hpo/HPO-Qwen3.5-35B-A3B) | [`hpo`](https://github.com/MSR-Orchard/Self-HPO/tree/main/harnesses/hpo) | 71.6 | 61.4 | 66.0 | 66.3 |
> | Self-HPO | [`Self-HPO-Qwen3.5-35B-A3B`](https://huggingface.co/self-hpo/Self-HPO-Qwen3.5-35B-A3B) | [`self-hpo`](https://github.com/MSR-Orchard/Self-HPO/tree/main/harnesses/self-hpo) | 69.5 | 59.7 | 65.2 | 64.8 |
file: `README.md`
> In the H-step, HPO uses Claude Opus 4.8 to propose harness revisions, while Self-HPO uses the current policy itself.
limits: none stated in the repo (number of runs, seeds and per-round contributions of harness vs RL are not given in the README); each row changes both policy weights and harness.

### 2. technique: A harness candidate is promoted only if its search-set average beats the best kept harness by 1.0 point, it gains more tasks than it loses vs seed, and its mechanism acted on at least one task; a McNemar p is recorded.
file: `scripts/h_step/record_result.py`
> PROMOTE_MARGIN = 1.0
file: `scripts/h_step/record_result.py`
> promoted = avg >= anchor + PROMOTE_MARGIN and len(gained) > len(lost) and len(acted) > 0

### 3. technique: Each harness mechanism records an ACT_MARKER only when it actually acts, so the search splits gains and losses into acted tasks vs untouched tasks, where differences are sampling noise.
file: `scripts/h_step/record_result.py`
>            "note": "mechanism.acted = tasks where the mechanism acted (its ACT_MARKER was recorded); on not_acted tasks the "
>                    "mechanism did not act, so gains and losses there mostly come from run-to-run sampling variation."},

### 4. technique: Proposals must add exactly one mechanism on top of the parent harness; a check rejects candidates that drop any parent method or keep under 0.85 of the parent's code lines.
file: `scripts/h_step/parent_check.py`
> if cov < 0.85:
>     print(f"PARENT_CHECK=fail LINE_COVERAGE={cov:.2f} ({present}/{len(pl)} of {parent}'s code lines present) -- you GUTTED/REWROTE the parent's mechanism. Keep its code verbatim and only APPEND your new method + a few wiring lines.")

### 5. technique: Before costly evaluation, a gate statically rejects mechanisms that touch local files instead of the remote sandbox, then runs the candidate on 3 real tasks and requires its marker to fire; rejections go back to the proposer session up to 5 fixes.
file: `scripts/h_step/fire_gate.py`
>     fail("LOCAL FILE ACCESS -> your mechanism will silently no-op on EVERY task. Found: " + "; ".join(bad) +
file: `scripts/h_step/run_h_step.sh`
>     { echo "fire_gate (the candidate run on 3 real tasks):"; tail -c 4000 "$R.fg"; } > "$R"; return 1
file: `scripts/h_step/run_h_step.sh`
>     for fix in 0 1 2 3 4; do

### 6. technique: The harness proposer gets machine-computed failure diagnostics (no LLM): missed gold source files, failures that touched every required file, and diffs present in trajectories but lost from the final submission.
file: `scripts/h_step/build_experience.py`
>   experience/coverage_gap.json    per failed task: required source files vs files the model changed
>   experience/precision_gap.md     failures that changed every required file and still failed
>   experience/submission_loss.md   failures with a `diff --git` in the trajectory but none in the final patch

### 7. technique: Each later round's harness search set is the training tasks the policy never solved in the previous RL rollouts.
file: `scripts/h_step/build_search_set.py`
>     hard = sorted(attempted - solved)
file: `README.md`
> The tasks it never solves become the search set of the next H-step.

### 8. technique: The HPO harness holds the first submission for a one-time test-contract grounding check, bounces empty submissions, injects a submit-now rescue 15 steps or 150 s before the budget, and replaces patches that fail `git apply --check` with the live diff.
file: `harnesses/hpo/agent.py`
>     MARGIN = 30
>     RESCUE_STEP_MARGIN = 15
>     RESCUE_TIME_SECONDS = 150.0
file: `harnesses/hpo/agent.py`
>             self._grounded = True
>             self._answer_dangling_toolcalls(
>                 "submission held — a one-time test-contract grounding check was triggered; "
>                 "see the next message")
file: `harnesses/hpo/agent.py`
>         if self._sub_applies_clean(sub):
>             return
>         auth = self._authoritative_diff()

### 9. instance: The policy-proposed Self-HPO harness audits files touched during exploration against files in the submitted patch and swallows the first submit; its diff command (`git diff --cached HEAD || git diff HEAD`) is the form the proposer prompt warns returns nothing for unstaged changes. (unmeasured)
file: `harnesses/self-hpo/agent.py`
>             result = self.env.execute({"command": "cd /testbed && git diff --cached HEAD 2>/dev/null || git diff HEAD 2>/dev/null"})
file: `scripts/h_step/propose_prompt.tmpl`
> For the current changes use `self.repo_diff()` (all changes vs HEAD, new files included); `git diff --cached HEAD` alone returns nothing when the changes are not staged.

### 10. technique: When the policy itself serves as the proposer through a proxy, a pre-call hook strips reasoning/thinking blocks from assistant history.
file: `scripts/h_step/strip_thinking_hook.py`
> """litellm proxy pre-call hook: strip reasoning/thinking from the assistant history."""
