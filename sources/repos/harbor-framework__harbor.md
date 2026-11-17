---
repo: harbor-framework__harbor
url: https://github.com/harbor-framework/harbor
commit: f6cf2e2e86a102a9d2980ce8888f4bda251aa998
studied: 2026-11-16
files_read: [README.md, AGENTS.md, rfcs/0001-trajectory-format.md, rfcs/0002-simulated-users.md, rfcs/0003-secure-rewardkit-workers.md, adapters/ADAPTER_CONTRIBUTING.md, adapters/aider_polyglot/README.md, examples/tasks/verifier-mode-matrix/README.md, packages/rewardkit/README.md, packages/rewardkit/src/rewardkit/sandbox.py, src/harbor/agents/terminus_2/terminus_2.py, src/harbor/trial/simulated_user.py, CHANGELOG.md]
---
Harbor is a harness for evaluating agents (Claude Code, Codex CLI, OpenHands and others) on containerized tasks at scale, from the Terminal-Bench authors, with a trajectory format, a verifier library and its own Terminus-2 agent. Its useful content is about eval integrity (reward hacking by submissions, parity with upstream benchmarks), multi-turn evaluation with simulated users, and how Terminus-2 manages its context.

## Items

### 1. technique: Grader isolation: the verifier runs the agent's submission as a fresh unprivileged UID that cannot touch /tests or /logs/verifier, inherits no environment, has stdout capped at 16 MiB, and returns only raw observations that root-side code judges
file: `packages/rewardkit/src/rewardkit/sandbox.py`
> Requires root in a disposable Linux verifier container. The worker cannot
>     read or write ``private_paths``, gain privileges, or leave processes
>     behind. ``env`` is the whole environment; nothing is inherited. Stdout and
>     each declared output are capped at ``max_output_bytes``.
file: `packages/rewardkit/src/rewardkit/sandbox.py`
> private_paths: tuple[Path, ...] = (Path("/tests"), Path("/logs/verifier"))
>     env: Mapping[str, str] = field(default_factory=dict)
>     max_output_bytes: int = 16 * 2**20
file: `rfcs/0003-secure-rewardkit-workers.md`
> most verifiers import or execute what the agent submitted, as root,
> in the process that decides the reward. The submission can then patch the
> assertions, write the reward file, read the expected answers, or leave a process
> behind to do any of these after grading.

### 2. finding: A per-task unprivileged-worker verifier resisted all 21 catalogued cheats, and a survey found 22 tasks already carrying their own privilege drop, some still running assertions beside the submission
file: `rfcs/0003-secure-rewardkit-workers.md`
> [PR 2114](https://github.com/harbor-framework/terminal-bench/pull/2114) built
> that for one task and resisted all 21 cheats from
> [PR 2097](https://github.com/harbor-framework/terminal-bench/pull/2097). But the
> privilege dropping, staging, and process cleanup live in that one task's test
> harness, and the survey below found 22 tasks already carrying a privilege drop
> of their own, some of which still run assertions next to the submission.
file: `rfcs/0003-secure-rewardkit-workers.md`
> A nonzero exit is an observation.
limits: one task tested against one set of 21 cheats; the RFC lists vectors left open (submissions needing root, services under other users, Harbor's own artifact transfer) and marks toolchain exploitation as only "Reduced".

### 3. technique: Terminus-2 compacts context when free tokens drop below 8000: one subagent summarizes, a fresh-context subagent asks what the summary is missing, and a full-context subagent answers, and the handoff replaces chat history
file: `src/harbor/agents/terminus_2/terminus_2.py`
> proactive_summarization_threshold: int = 8000,
file: `src/harbor/agents/terminus_2/terminus_2.py`
> **Step 2: Question Asking (SUBAGENT 2)**
>         - Message history: [] (fresh start, no conversation context)
>         - Prompt: Given the original task, summary from Step 1, and current terminal screen,
>         generate questions about information missing from the summary.
file: `src/harbor/agents/terminus_2/terminus_2.py`
> **Why three steps?** This question-answer approach ensures the summarization doesn't
>         lose important details - the questions subagent identifies gaps, and the answers
>         subagent (with full context) fills them in.
file: `src/harbor/agents/terminus_2/terminus_2.py`
> # Remove the most recent pair of messages (user + assistant)

### 4. technique: Terminal output over 10000 bytes is cut to its first and last halves with a marker that states how many interior bytes were omitted
file: `src/harbor/agents/terminus_2/terminus_2.py`
> def _limit_output_length(self, output: str, max_bytes: int = 10000) -> str:
file: `src/harbor/agents/terminus_2/terminus_2.py`
> f"{first_portion}\n[... output limited to {max_bytes} bytes; "
>             f"{omitted_bytes} interior bytes omitted ...]\n{last_portion}"

### 5. technique: Trajectories mark compaction steps with a context_management boundary ("replace") so evaluators reconstruct what the agent actually saw, while pre-boundary steps stay for audit
file: `rfcs/0001-trajectory-format.md`
> Steps preceding the boundary are preserved in the trajectory for auditability but are NOT part of the agent's context window for post-boundary steps. Evaluation tools reconstructing the agent's input context for any post-boundary step MUST use the boundary's observation content, not the pre-boundary steps.
file: `src/harbor/agents/terminus_2/terminus_2.py`
> "context_management": {
>                                 "type": "compaction",
>                                 "boundary": "replace",
>                             }

### 6. instance: The trajectory format stores prompt and completion token IDs so RL training avoids retokenization drift, and records cached vs total prompt tokens (unmeasured)
file: `rfcs/0001-trajectory-format.md`
> - Token IDs enable accurate reinforcement learning training by avoiding retokenization drift
file: `rfcs/0001-trajectory-format.md`
> - Clarified that `prompt_tokens` includes ALL input tokens (both cached and non-cached), with `cached_tokens` tracking the subset that were cache hits

### 7. technique: Multi-turn evaluation with a simulated user: a second agent gets the task as a private goal and talks to the target agent through a chat command; the target receives no instruction file, and the verifier scores final environment state
file: `src/harbor/trial/simulated_user.py`
> You are playing the role of a human user who wants an agent to complete a
> task. Your goal is given at the end of this prompt. It is private to you; the
> agent cannot see it, so convey it through your messages.
file: `rfcs/0002-simulated-users.md`
> The **target agent receives no instruction file**. Everything it learns about the task arrives through the simulated user's messages. This information asymmetry is what makes the simulation meaningful.
file: `rfcs/0002-simulated-users.md`
> Reward is computed from environment state; which process did the work is irrelevant to scoring.

### 8. instance: Porting a benchmark into a new harness requires demonstrated parity: same pinned agent, dated model ID and prompts on both sides, run-score ranges must overlap, uncertainty reported as SEM, runs scaled up symmetrically (unmeasured)
file: `adapters/ADAPTER_CONTRIBUTING.md`
> The two sides match if and only if their run-score ranges overlap:
file: `adapters/ADAPTER_CONTRIBUTING.md`
> Equivalently, neither side's lowest run may exceed the other side's highest run. Close means with non-overlapping ranges do not constitute a match. Non-overlap should be treated as a systematic adaptation error until evidence indicates otherwise.
file: `adapters/ADAPTER_CONTRIBUTING.md`
> | 4 | Distinguish randomness from systematic error | Disagreements persist across runs | Tasks that fail on Harbor in every run (or succeed in every run) while flipping on the original side indicate a systematic issue. Disagreements that shuffle across runs indicate noise. |

### 9. instance: Tasks ship a reference solution, and an oracle agent runs it before any agent evaluation to prove each task is solvable and the verifier is not broken (unmeasured)
file: `adapters/ADAPTER_CONTRIBUTING.md`
> However, before running parity, you need to validate that the tasks are theoretically solvable by agents with no environment or test issues.
file: `AGENTS.md`
> - `solution/` (optional) - Reference solution
file: `adapters/aider_polyglot/README.md`
> # Run with oracle solution to sanity-check the verifier
