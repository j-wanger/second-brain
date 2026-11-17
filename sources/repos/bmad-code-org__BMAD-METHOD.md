---
repo: bmad-code-org__BMAD-METHOD
url: https://github.com/bmad-code-org/BMAD-METHOD
commit: a867e1604b365d48ea03cbd109da1066ba0c84bc
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/toolsmith/subagent-patterns.md, docs/toolsmith/agents-with-memory.md, docs/toolsmith/bmad-eval.md, docs/toolsmith/write-a-good-skill.md, docs/existing-codebases/theory-of-project-context.md, docs/build/autonomous-development-loops.md, docs/plan/prepare-long-documents-for-agents.md, skills/bmad-toolsmith/shapes/memory-agent/assets/wake-template.py, skills/bmad-eval/scripts/run_triggers.py, skills/bmad-build-auto/step-04-review.md, skills/bmad-build-auto/plan-template.md, skills/bmad-code-review/step-02-review.md, skills/bmad-shard-pro/scripts/shard_tool.py]
---
A framework of agent skills (prompt workflows plus Python helper scripts) for agent-assisted software delivery: planning, building, reviewing, project-context files, memory agents, and an eval runner for skills.

## Items

### 1. idea: Agent instructions are paid on every run while a corner case is paid only when it occurs, so leave exotic cases out and prefer deleting an instruction to hedging it
file: `AGENTS.md`
> - Skills, workflows, tasks, and agent definitions are prompt text an agent reads in full on every run. Length and ambiguity are paid on every run; a corner case is paid only when it occurs. So do not add instructions for exotic cases — the model usually handles them from context, and the reviewing human can correct it when it does not.
file: `AGENTS.md`
> - Prefer deleting an instruction to hedging it.

### 2. finding: On framework APIs absent from training data, a compressed docs index in AGENTS.md passed 100% vs 53% with no docs, 53% for an unaided skill and 79% for a skill with explicit invoke instructions; the unaided skill was never invoked in 56% of cases
file: `docs/existing-codebases/theory-of-project-context.md`
> | No documentation | 53% |
> | Reusable skill, unaided | 53% |
> | Same skill, with explicit instructions to invoke it | 79% |
> | **Compressed documentation index in `AGENTS.md`** | **100%** |
file: `docs/existing-codebases/theory-of-project-context.md`
> knowledge the model did not have, rather than a restatement of the repo. The
> index was 8KB, compressed from 40KB with no loss in performance.
file: `docs/existing-codebases/theory-of-project-context.md`
> The other half matters as much. The unaided skill was **never invoked in 56%
> of cases**; telling the agent to use it raised that above 95% and still
> capped at 79%, with outcomes swinging on small wording changes.
limits: reported second-hand from an unnamed "controlled comparison"; one task family (framework APIs absent from training data); model, sample size and trials not stated; outcomes noted to swing on small wording changes.

### 3. finding: Repository instruction files measured present vs absent showed no success-rate improvement and +20% inference cost; randomly generated rules matched expert-curated ones in one study
file: `docs/existing-codebases/theory-of-project-context.md`
> Measured present versus absent, repository instruction files show **no
> improvement in success rate and +20% inference cost.** The result has been
> replicated on real repositories, with failures traced to implementation skill
> gaps rather than missing repository knowledge. In one study at scale, randomly
> generated rules matched expert-curated ones.
file: `docs/existing-codebases/theory-of-project-context.md`
> Those files overwhelmingly restate what the repository already holds —
> structure, stack, architecture summaries. The studies measured *derivable*
> written context, not written context in general.
limits: cited studies are not named; authors note the studies measured derivable written context (restatements of the repo), not written context in general.

### 4. idea: Agents often skip retrieval they must choose to do, so anything the agent must follow belongs in always-loaded context, and pointers out of it need a trigger the agent can observe rather than judge
file: `docs/existing-codebases/theory-of-project-context.md`
> An index the agent must choose to fetch gets skipped; an index already in
> context does not. Anything the agent must follow goes in `AGENTS.md`. Pointers
> out of it must name a trigger the agent can *observe* — a path, a file type, a
> concrete task — never one it must judge.

### 5. idea: Store in agent context only what is expensive to derive (intent, rationale, rejected options, policy, divergent conventions, observed pitfalls); never what the code already says, since stored copies go stale and cost tokens every call
file: `docs/existing-codebases/theory-of-project-context.md`
> So what the agent can read cheaply first-hand is read live and never stored.
> A stored copy goes stale and costs tokens on every call. A line that stops
> the same costly rediscovery every session stays, even if the agent could
> eventually find it.
file: `docs/existing-codebases/theory-of-project-context.md`
> **A policy or pitfall is removed only when what it is about is gone** —
> deleted, or now enforced by a tool — **or when a human removes it.** Absence
> of recent failures is never grounds: a working rule erases the evidence that
> it is still needed.

### 6. technique: A memory agent's wake script prints only the five identity files plus a memory map (folder file counts, newest 8 dated files, undistilled raw files, last-tended date), not the memory files, so waking cost stays flat as memory grows
file: `skills/bmad-toolsmith/shapes/memory-agent/assets/wake-template.py`
> RECENT_COUNT = 8
file: `skills/bmad-toolsmith/shapes/memory-agent/assets/wake-template.py`
> tended (memory/.tended) with the session notes written since, and
> memory/pending.md when it has content. The memory files themselves are not printed; the agent
> reads the ones a conversation reaches. In --pulse mode it also appends
file: `docs/toolsmith/agents-with-memory.md`
> The memory files themselves do not load. The agent reads what a conversation reaches, so waking costs the same however much it knows. It finds things with `ls` and `grep`, and there is no index to maintain.

### 7. instance: Memory kept as small one-subject files where standing files are replaced (not appended), handed-over material stays raw and is distilled, and memory is periodically tended rather than grown (unmeasured)
file: `docs/toolsmith/agents-with-memory.md`
> - **Standing files say what is true now.** Sections are replaced, not appended. Only a `## History` section takes dated lines, at turning points.
> - **Handed-over material goes to `raw/`.** It stays as given. The agent distills it into subject files that link back, and reads those from then on.
> - **The agent writes as it goes.** Sessions often end with no warning.
file: `docs/toolsmith/agents-with-memory.md`
> Memory stays useful by being tended, not by growing. When the map shows session notes since the last tending, the agent distills raw files, merges duplicate subject files, updates standing files a recent session contradicted, raises what you should hear, and records the date. Nothing is deleted for being old.

### 8. idea: Subagents save context only if the parent does not read the material first; pass work through files, and give parallel reviewers the material and a lens, not the parent's conclusion
file: `docs/toolsmith/subagent-patterns.md`
> This is the most common failure. If the parent reads every file before starting subagents, the tokens are already spent, and the main reason for the pattern is gone. It happens easily, because a helpful parent reads ahead.
file: `docs/toolsmith/subagent-patterns.md`
> Parallel reviewers only help if they judge independently. Give each one the material and a strong persona or lens, not your conclusion. A reviewer handed your opinion tends to confirm it.

### 9. technique: Code-review lenses run as subagents launched with file paths (never diff text), all spawned before any output is read; without subagents, standalone prompts are written for the user to run in separate sessions
file: `skills/bmad-code-review/step-02-review.md`
> `{diff_file}`, `{claims_file}`, `{plan_file}`, and `{ticket_file}` are paths: substitute the absolute path and let the lens read the file — a launch prompt never carries diff text, and the child's working directory is not yours.
file: `skills/bmad-code-review/step-02-review.md`
> When running lenses as subagents, spawn every reviewer before reading or reacting to any of their output; begin collection only once all are launched.

### 10. technique: The unattended build worker caps its review-repair loop at 5 iterations, then halts with status blocked; orchestrators read plan-file status rather than chat output and treat blocked as a routing signal
file: `skills/bmad-build-auto/step-04-review.md`
> If it exceeds 5, append the triage-log entry for this pass, then HALT with status `blocked` and blocking condition `review repair loop exceeded 5 iterations (non-convergence)`.
file: `docs/build/autonomous-development-loops.md`
> - Read `status`, the blocking condition (`blocked_reason`, or `## Auto Run Result`), and `followup_review_recommended` rather than inferring success from chat output alone
file: `docs/build/autonomous-development-loops.md`
> - Handle `blocked` as a routing signal, not just a failure signal

### 11. technique: Trigger evals detect skill loading with a per-attempt canary token placed only in the synthetic skill's body, so a harness listing skill names cannot fake a hit; each query runs several times
file: `skills/bmad-eval/scripts/run_triggers.py`
> Detection is a canary, the same on every harness. The synthetic skill's body asks the model
> to begin its reply with a token unique to that attempt; the token appearing in what the
> harness printed is the load. The skill's name and description never contain the token, so a
> harness that lists its discovered skills at startup cannot fake a hit.

### 12. idea: Evaluate a skill against the bare model and against a minimal version, with at least three runs per case; retire a skill the bare model matches, since the bare model improves each release
file: `docs/toolsmith/bmad-eval.md`
> A skill the bare model matches should be retired, not patched. The bare model improves with each release, so a baseline run is worth repeating.
file: `docs/toolsmith/bmad-eval.md`
> Firing and output are both probabilistic, so one run proves little. Three runs per case is the floor for a settled result, and a result from fewer is reported as a quick look.

### 13. technique: Long documents past about 50 KB are split word for word into named shards with a map file, and a script checks the shards join back into the original exactly
file: `docs/plan/prepare-long-documents-for-agents.md`
> - A document agents work from is past about 50 KB (roughly 8,000 words).
file: `skills/bmad-shard-pro/scripts/shard_tool.py`
> def join_difference(folder: Path, plan: dict, source: list[str]) -> int | None:
>     """First source line the built shards no longer reproduce, or None when they join back exactly."""
