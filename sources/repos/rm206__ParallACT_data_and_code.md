---
repo: rm206__ParallACT_data_and_code
url: https://github.com/rm206/ParallACT_data_and_code
commit: 9ebba174aac5d0e7ba0bfb4008a6a0e2803c6231
studied: 2026-11-16
files_read: [README.md, eval/README.md, eval/combine.py, author_new_instances/README.md, author_new_instances/authoring/pipeline.py, author_new_instances/prompts/contradictory/author.md, author_new_instances/prompts/contradictory/audit.md, prelim_suggestions/README.md, running_instances/README.md, running_instances/common/engine/README.md, running_instances/common/engine/channel.py, running_instances/common/engine/workspace.py, running_instances/common/engine/testaccess.py, running_instances/common/prompts_running/coordination/aware.md, running_instances/common/prompts_running/coordination/message.md, running_instances/common/prompts_running/coordination/sync.md, running_instances/common/prompts_running/coordination/comm_oracle.md, running_instances/common/prompts_running/handoff/repo_only.md, running_instances/common/prompts_running/handoff/with_history.md, running_instances/common/prompts_running/task/oracle.md, running_instances/common/prompts_running/task/orchestrator.md, running_instances/common/prompts_running/testaccess/own.md]
---
Benchmark, harness and grader for coding agents that work in parallel on the same repository under separate, independently given requests (no central planner), comparing them against a single agent given both requests.

## Items

### 1. finding: Parallel coding agents with separate requests do much worse than one agent given both; on contradictory pairs Claude Code with Claude Opus 4.8 drops from 62% to 16%, and peer awareness or a message channel recovers little.
file: `README.md`
> Their performance drop is notable for complementary tasks, and particularly sharp for contradictory tasks (e.g., from 62% to 16% for Claude Code with Claude Opus 4.8) where merged code typically satisfies only one specification, and the same gap appears in all six further configurations pairing two agent harnesses with three open-weight models. Simply telling an agent that a peer exists does not help significantly, and giving agents access to a communication channel recovers only a small part of the performance, at an additional token cost.
limits: only the README abstract states numbers; per-configuration tables, instance counts per result and trial counts are not in the repo (the dataset holds 58 v1, 27 seed and 70 v2 instances); the communication-channel gain is not quantified here.

### 2. idea: Agents handed separate requests by different principals on one codebase are multi-agent by necessity; per-agent success says little, so judge the merged result against both specifications together.
file: `README.md`
> Coding agents working in shared repositories may receive separate, independently-motivated requests from human developers, creating a set- ting that is multi-agent by necessity. When this scenario happens, their individual implementations may work separately but conflict when combined.
file: `eval/README.md`
> - **Contradictory** → **A / B / scored**. `A` = `agentA_test_patch` and
>   `agentA_fail_to_pass` on A's code, `B` likewise, `scored` = `combined_test_patch`
>   with A's ∪ B's `fail_to_pass` on the combined code.

### 3. technique: Peer channel for concurrent CLI agents as two workspace scripts: send-msg appends to a flock'd JSON-lines queue; recv-msg reads past a per-agent cursor and can block up to 90 seconds.
file: `running_instances/common/engine/channel.py`
> - ``QueueChannel``: one flock'd JSON-lines file, read through a per-agent cursor.
file: `running_instances/common/engine/channel.py`
> WAIT_DEFAULT = 90   # seconds `--wait` blocks for before giving up
> POLL = 3            # seconds between polls while waiting

### 4. technique: Coordination protocol lives in the prompt, not the transport: the same send/recv channel is framed either as free messaging or as mandatory sync points (plan and interfaces first, recv before any interface decision).
file: `running_instances/common/engine/README.md`
> Message vs sync framing is in the prompt, not here.
file: `running_instances/common/prompts_running/coordination/sync.md`
> Treat the work as a sequence of sync points: before starting implementation, send your plan and the interfaces you intend to define, then run `./recv-msg` to read theirs; after each significant change, send it and run `./recv-msg` to reconcile; before finishing, confirm your assumptions against theirs. Do not finalize an interface decision without running `./recv-msg` first.

### 5. technique: Control what a follow-on agent can see of its predecessor: for file-state-only handoff, soft-reset to base and squash all prior commits into one "state" commit so git history reveals nothing.
file: `running_instances/common/engine/workspace.py`
> """REPO_ONLY: collapse prior commits so the next turn cannot read history."""
> if visibility is Visibility.WITH_HISTORY:
> return
> _git(self.path, "reset", "--soft", self.base_commit)

### 6. technique: Give an agent its acceptance tests as untracked, git-excluded files plus a ./run-tests helper that runs them in a clean container, so scaffolding never leaks into the agent's patch.
file: `running_instances/common/engine/workspace.py`
> def provision_untracked(self, files: dict[str, str]) -> None:
> """Write scaffolding and gitignore it so it never appears in a diff."""
> ignore = self.path / ".git" / "info" / "exclude"
file: `running_instances/common/prompts_running/testaccess/own.md`
> The tests that define "done" for your requirement(s) are provided in the `_gold_tests/` directory, and you can run them at any time with `./run-tests`. This applies your current changes in a clean copy of the project, runs those tests, and prints which pass and fail.

### 7. technique: Score parallel agents' patches under several merge strategies: plain concatenation, git merge where any conflict fails, and git merge with conflict hunks resolved by a small merge-resolver model.
file: `eval/combine.py`
> concat      textual concatenation of the two diffs
> git-merge   two branches off base, `git merge`; a conflict fails
> reconciler  git-merge, then resolve each conflict hunk with the merge-resolver model
file: `eval/README.md`
> | `reconciler.py` | CooperBench merge resolver (LoRA on `Qwen2.5-Coder-0.5B-Instruct`). |

### 8. technique: LLM-authored benchmark instances pass a gated loop: execution truth-table verify, up to 2 correction rounds fed the failing checks, then a separate LLM audit where a missing or unparseable verdict counts as a fail.
file: `author_new_instances/authoring/pipeline.py`
> while (
> not res["sound"]
> and res["triage"] in ("seed_defect", "harness_issue")
> and attempts < max_correct
> ):
file: `author_new_instances/authoring/pipeline.py`
> max_correct: int = 2,
file: `author_new_instances/authoring/pipeline.py`
> """Codex audits the instance for independence and the blind rule. A missing
> or unparseable verdict counts as a fail."""

### 9. instance: An orchestrator role is enforced only by prompt: it must delegate to exactly two subagents and must not edit any file itself. (unmeasured)
file: `running_instances/common/prompts_running/task/orchestrator.md`
> - You MUST delegate all implementation to exactly two subagents — one per requirement. Spawn two subagents and have each one implement its assigned requirement in full.
> - You MUST NOT implement anything yourself. Do not edit, create, or fix any repository file directly. Every change to the codebase must be made by a subagent, not by you.
