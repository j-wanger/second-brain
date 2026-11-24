---
repo: bmad-code-org__BMAD-METHOD
url: https://github.com/bmad-code-org/BMAD-METHOD
commit: a867e1604b365d48ea03cbd109da1066ba0c84bc
studied: 2026-11-16
deepened: 2026-11-16
files_read: [README.md, AGENTS.md, docs/toolsmith/subagent-patterns.md, docs/toolsmith/agents-with-memory.md, docs/toolsmith/bmad-eval.md, docs/toolsmith/write-a-good-skill.md, docs/existing-codebases/theory-of-project-context.md, docs/build/autonomous-development-loops.md, docs/plan/prepare-long-documents-for-agents.md, skills/bmad-toolsmith/shapes/memory-agent/assets/wake-template.py, skills/bmad-eval/scripts/run_triggers.py, skills/bmad-build-auto/step-04-review.md, skills/bmad-build-auto/plan-template.md, skills/bmad-code-review/step-02-review.md, skills/bmad-shard-pro/scripts/shard_tool.py, skills/bmad-eval/references/grader.md, skills/bmad-eval/references/self-improvement.md, skills/bmad-eval/references/description-optimization.md, skills/bmad-eval/references/harness.md, skills/bmad-eval/references/eval-format.md, skills/bmad-eval/scripts/aggregate_benchmark.py, skills/bmad-eval/scripts/run_evals.py, skills/bmad-toolsmith/canon.md, skills/bmad-toolsmith/lenses/lens-leanness.md, skills/bmad-toolsmith/lenses/lens-determinism.md, skills/bmad-toolsmith/lenses/lens-trigger.md, skills/bmad-toolsmith/approaches/from-logs.md, skills/bmad-toolsmith/approaches/eval-loop.md, skills/bmad-toolsmith/scripts/read_session_log.py, skills/bmad-toolsmith/scripts/cut_check.py, skills/bmad-build-auto/references/claims-check.md, skills/bmad-build-auto/references/deletion-check.md, skills/bmad-build-auto/review-prompts/verification-gap.md, skills/bmad-build-auto/review-prompts/edge-case-hunter.md, skills/bmad-deep-recon/references/verification.md, skills/bmad-deep-recon/references/codebase-verifier.md, skills/bmad-deep-recon/scripts/recon_kit.py, skills/bmad-party-mode/references/mode-subagent.md, skills/bmad-party-mode/references/party-memory.md, skills/bmad-project-context/references/best-practices.md, docs/existing-codebases/getting-deeper.md, CHANGELOG.md]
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

### 14. finding: Adding a named-set generalization pass to the Edge Case Hunter reviewer (catch diffs that special-case some members of an enum or status set) raised catch rate from 50% to 100% on a real regression, at a 19% token cost per run
file: `CHANGELOG.md`
> * **Edge Case Hunter: named-set generalization pass** (#2524). Catches diffs that special-case some members of a fixed set (enum, status code, sentinel, flag) while leaving the rest as silent unhandled branches. Measured catch-rate improvement of 50% to 100% on a real regression, at a 19% token cost per run.
file: `skills/bmad-build-auto/review-prompts/edge-case-hunter.md`
> - Consider implicit branches: the diff special-cases or changes the handling of one or more members of a fixed set of values — enums, status codes, sentinels, type tags, flags, value ranges. The rest of the set is implicit branches (e.g. the diff changes the `RED` and `YELLOW` cases of a `RED`/`YELLOW`/`GREEN` enum; `GREEN` is the implicit branch)
limits: measured on "a real regression" (a single case); number of runs, model and how catch rate was computed are not stated; changelog entry, not a writeup.

### 15. technique: Claims check: the code reviewer is given the plan's path but reads it only after path tracing is finished, treats the plan as testimony rather than evidence, and files a finding only for each claim it falsifies against the traced code
file: `skills/bmad-build-auto/review-prompts/edge-case-hunter.md`
> - **claims_file** — Path to the plan this change was built from. Do NOT read it before Step 5: the path tracing in Steps 2–3 must finish before the claims are seen.
file: `skills/bmad-build-auto/references/claims-check.md`
> It is the plan the change was built from. Read only its `## Intent` and `## Tasks & Acceptance` sections — the claims live there; ignore the rest of the file. The plan is the change's own account of itself: testimony, not evidence — a claim repeated in a code comment is still the same claim, not confirmation. Extract each checkable claim — what the change does, what it preserves, ordering, arithmetic, and parity with existing code ("exactly as X does") — then try to falsify each one against the code you have already traced. Where your trace is not enough to decide, read the code that decides it: the compared-to function, the actual callee, the state the claim assumes.

### 16. technique: A verification-gap reviewer files a missing-test finding only when it can name the concrete regression the test would catch (the "Demonstration"), and does not count source-text, no-throw, snapshot-only, mock-call or mocked-integration tests as coverage
file: `skills/bmad-build-auto/review-prompts/verification-gap.md`
> A gap finding is a request to add or change one test. File it only when you can name a specific regression that test would catch. If no such test is worth writing, there is nothing to file.
file: `skills/bmad-build-auto/review-prompts/verification-gap.md`
> A test counts only when it runs normally and an assertion observes the changed output, branch, or contract. These do not count: assertions on source text; success, no-throw, or snapshot-only checks; mock or log-call checks; manual checks; tests that mock away the integration; end-to-end tests that pass through without checking the changed output; stale assertions or fixtures. For example, `expect(x ?? DEFAULT).toBe(DEFAULT)` passes when `x` is missing.

### 17. technique: Research claims are verified as material lands, by fresh-context verifier subagents, not by an end-of-run rewrite; status changes are appended to a ledger where the last status per claim wins, and an optional red-team skeptic gets only the conclusion, no supporting evidence
file: `skills/bmad-deep-recon/references/verification.md`
> The trust layer — the same rules whatever produced the material (a native run's digests or a processed import). Verification happens **as material lands**, per dimension, in fresh-context verifier subagents reading digest files — never as an end-of-run rewrite pass over an hour of accumulated context. Late-pass rewrites degrade reports; landing-time checks improve them.
file: `skills/bmad-deep-recon/references/verification.md`
> When it runs: for each major conclusion, a **fresh-context** skeptic subagent — the conclusion and a search budget, no supporting evidence, no run context — hunts for disconfirming evidence: the bear case, failed attempts, contrary data, the strongest good-faith argument the conclusion is wrong.
file: `skills/bmad-deep-recon/scripts/recon_kit.py`
>                 by_ref[int(ref_m.group(1))] = status  # last status wins per ref

### 18. technique: Deterministic helpers keep research claims honest over time: each claim class gets a re-check window in months from its publication date, and code citations (`path:line (symbol) @ sha`) are re-found in git as anchored, moved, incomplete or missing
file: `skills/bmad-deep-recon/scripts/recon_kit.py`
>   staleness CLAIMS_JSON --windows JSON [--today YYYY-MM-DD]
>       Given claims [{claim, class, pub_date}] and a months-per-class map
>       (e.g. '{"size/growth": 18, "pricing": 3}'), compute each claim's
>       re-check date, flag stale ones, and report the earliest re-check.
file: `skills/bmad-deep-recon/scripts/recon_kit.py`
>   anchors RESEARCH_MD --repo PATH [--at REV]
>       Re-find each `path:line (symbol) @ sha` and `sha "subject" #pr`
>       citation in git. A code claim is anchored, moved, incomplete,
>       missing or unknown-commit; a history claim is anchored,
>       subject-mismatch, pr-mismatch or unknown-commit.
file: `skills/bmad-deep-recon/references/codebase-verifier.md`
> Open only through git at the commit, never your harness's file or search tools or `git status`, which see the working tree (`git show <commit>:<path> | cat -n`, `git grep -n <pattern> <commit> -- <paths>`, `git show <sha>`, `gh pr view <number>`), with the excluded paths left out.

### 19. technique: The LLM-judge grader puts the burden of proof on a passing grade (uncertain means fail, no partial credit) and also critiques the rubric, listing assertions a wrong output would pass and outcomes no assertion covers
file: `skills/bmad-eval/references/grader.md`
> The grader has a second job that matters as much as the first: it critiques the rubric. A passing grade on a weak assertion is worse than useless, because it reads as proof while measuring nothing, so the grader flags assertions that a wrong output would also pass and names important outcomes that no assertion covers.
file: `skills/bmad-eval/references/grader.md`
> - No partial credit. Each expectation is pass or fail.
> - The burden of proof is on a passing grade, so when the evidence is uncertain the expectation fails.

### 20. technique: Skill descriptions are tuned against about twenty near-miss queries split 60/40 (stratified, fixed across rounds); the improver sees only train failures plus its earlier attempts, runs up to five rounds, and the winner is chosen by held-out test score
file: `skills/bmad-eval/references/description-optimization.md`
> Generate about twenty near-miss queries, roughly half that should trigger the skill and half that should not. The signal lives in the near misses, so make the should-not queries share keywords, domain, and phrasing with the should queries.
file: `skills/bmad-eval/references/description-optimization.md`
> Split the queries into a train set and a test set, 60 percent train and 40 percent test, stratified so the should and should-not ratio is preserved in both halves.
file: `skills/bmad-eval/references/description-optimization.md`
> Also hand the improver the descriptions it already tried and why each fell short, so it tries something structurally different rather than nudging the same wording round after round. Without this, the loop tends to oscillate between two phrasings that each fix one failure and reintroduce the other.
file: `skills/bmad-eval/references/description-optimization.md`
> Apply the new description, re-measure train and test, and record both scores plus the description text for this round. Continue for up to five rounds.

### 21. idea: An automated prompt-improvement loop should change one thing per round, revert any round that regresses, stop at a fixed round bound, act only on findings the eval confirms, and fix the class of failure rather than the case; reaching for ALL-CAPS rules signals symptom-patching
file: `skills/bmad-eval/references/self-improvement.md`
> | one change per round | a round whose delta cannot be attributed to a specific fix |
> | revert on regression | building the next round on a change that made things worse |
> | round bound | a loop that runs away instead of handing back to a human |
file: `skills/bmad-eval/references/self-improvement.md`
> The failure that ends most auto-iterate loops is fixing the example instead of the cause. A case fails because the skill mishandled a class of input; patching the skill to special-case that one input passes the case and leaves the class broken, and often the patch is a hardcoded branch that makes the skill worse.
file: `skills/bmad-eval/references/self-improvement.md`
> When a proposed fix reaches for ALL-CAPS ALWAYS or NEVER or a stack of MUSTs, treat that as a warning sign.

### 22. technique: Multi-turn skills are evaluated single-shot by prepending a bracketed state prefix that tells the skill where in its flow this turn lands and what the user already said
file: `skills/bmad-eval/scripts/run_evals.py`
> def compose_prompt(case: dict) -> str:
>     """Prepend the state_prefix, a bracketed prime that places the skill mid-workflow."""
file: `skills/bmad-eval/references/eval-format.md`
> The runner prepends the `state_prefix` to `input` and sends the combined text as a single message. One input then exercises any mid-workflow moment: a clarifying turn, a correction, a resume after an interruption. Only a case where the conversation arc itself is the deliverable needs real multi-turn.

### 23. idea: Write a prompt's destination, not its route: state stance, outcome, consumer, bar and non-inferables and let the model find the path; when adding a line after a failure, first classify the failure, since each kind needs a different form
file: `skills/bmad-toolsmith/canon.md`
> Write the destination instead. A goal-stated prompt holds five things: the **stance** (who the model is to the user), the **outcome** (what must exist), the **consumer** (who acts on it without the conversation in the room), the **bar** (what they need true of it), and the **non-inferables** (persona, posture, institutional knowledge, wiring, rules with consequences). Then stop; the outcome and its consumer imply the process. The consumer is the highest-leverage line: completeness, rigor and tone derive from it.
file: `skills/bmad-toolsmith/canon.md`
> When a line exists because of a failure you saw, decide what kind of failure it was before writing the line, since each kind takes a different form. A rule the model skipped takes the rule with its reason. Output in the wrong shape takes a contract that says what the output is. A piece left out takes a slot in the template where it goes. A wrong move under some condition takes that condition, stated as something the model can observe. A fix in the wrong form patches nothing.

### 24. idea: Judge prompt structure by running it against a five-line version on the same input; cheaper signals are output variance on one input run five times (identical means over-determined, scattered means under-specified) and sameness across different inputs
file: `skills/bmad-toolsmith/canon.md`
> You cannot judge structure from inside one run. Write the smallest version, around five lines: role, outcome, consumer, and any rule whose absence has done damage. Run both on the same input.
file: `skills/bmad-toolsmith/canon.md`
> Cheaper signals: one input five times (identical means over-determined, scattered means under-specified); different inputs (alike outputs mean the template out-shouts the input); steps marched in order.

### 25. idea: Split work at the script/prose boundary: work with one right answer per input (parsing, counting, diffing, validating) belongs in a script; a script that classifies meaning with a regex, or swallows errors, is a defect because the model treats its output as success
file: `skills/bmad-toolsmith/lenses/lens-determinism.md`
> Lane: the boundary between script and prose. The bar: a script does work with one right answer per input; prose does work that turns on meaning. A line crossing either way is a defect.
file: `skills/bmad-toolsmith/lenses/lens-determinism.md`
> - A script that defers errors to the model: swallows an exception, warns and exits 0, or returns partial output with no reason. High; the model will treat it as success.
> - A script deciding meaning: a regex or string match classifying intent, tone or quality rather than locating a delimiter. Critical when it gates later behavior, high otherwise; it breaks when the phrasing shifts.

### 26. technique: Skill candidates are mined from the user's session logs: a script counts repeated requests and tool sequences and flags user corrections by their opening words; the corrections are the know-how, and a request with none likely needs no skill
file: `skills/bmad-toolsmith/scripts/read_session_log.py`
> A correction is a user message that opens with a word of refusal or redirection (no, don't, stop, wrong,
> wait, actually, instead, undo, revert, ...) or a request interrupted by the user. It is a heuristic; read the
> digest as leads, not verdicts.
file: `skills/bmad-toolsmith/approaches/from-logs.md`
> The corrections are the know-how a skill encodes; a request with none is probably one the model already does well and needs no skill.

### 27. idea: Read eval transcripts, not just grades, to diagnose prompt defects: many approaches tried means a vague instruction, one applied where it does not fit means too broad, stalling means no default, a helper rewritten every run means bundle a script; an assertion passing in both arms tests nothing
file: `skills/bmad-toolsmith/approaches/eval-loop.md`
> 4. Read the transcripts, not just the grades. Several approaches tried before one works: an instruction is too vague. An instruction followed where it does not apply: too broad. Stalling between alternatives: no default named. The same helper rewritten every run: bundle a script.
file: `skills/bmad-toolsmith/approaches/eval-loop.md`
> Sharpen or drop an assertion that passes in both arms, since it tests nothing the skill adds.

### 28. instance: Nested AGENTS.md files may never load, because several harnesses build the instruction chain once at session start; prefer path-qualified lines at the root, and delete a human-written instruction only on one of four stated grounds (unmeasured)
file: `skills/bmad-project-context/references/best-practices.md`
> Check, never assume: several harnesses build the instruction chain once at session start, root down to the working directory, so a nested file is invisible to the session that later edits into that subtree. Unverified means path-qualified lines at root instead — "in `src/importer/`: ..." — cheaper than a file nobody loads.
file: `skills/bmad-project-context/references/best-practices.md`
> Brevity is not grounds, nothing failing lately is not grounds, "the agent could derive it" is not grounds, and **"it is discoverable somewhere in the repository" is never, alone, grounds** — that is the reasoning that empties good files.

### 29. technique: Multi-agent room memory is an append-only log per group; on entry a reader subagent distills it into a brief of a few hundred tokens instead of loading the raw log, and corrections are new entries that supersede old ones
file: `skills/bmad-party-mode/references/party-memory.md`
> The log is append-only and grows every session, so don't pull the raw file into the party. Hand a reader subagent the memlog path (`{workflow.memory_dir}/{active}/.memlog.md`) and have it return a compact brief — a few hundred tokens of *where things stand now*, ready to play in character.
file: `skills/bmad-party-mode/references/party-memory.md`
> The memlog is append-only by design — no surgical delete. To wipe a party's memory, delete its folder (`{workflow.memory_dir}/{active}/`). To correct a wrong memory, append a new entry that supersedes it; the room reads the latest state.

### 30. instance: Multi-persona discussion runs one standing subagent per persona, each handed the whole room every round, with reasoning left free but form constrained (a sentence or three); Claude Code agent teams proved point-to-point, not broadcast, so the lead must relay turns (unmeasured)
file: `skills/bmad-party-mode/references/mode-subagent.md`
> It's one room, not parallel one-on-ones. Every standing member hears everything said each round — the user's turn and every other persona's turn — even when it's not their turn to speak.
file: `skills/bmad-party-mode/references/mode-subagent.md`
> Trust their *thinking*: let them decide what to read and how to reach a view; don't script their substance with do-and-don't checklists — that's what produces lifeless blobs. But hold the *form*: a length cap (usually a sentence or three) and the instruction to react to what was just said rather than file a report. Constraining length and stance protects the conversation; constraining their reasoning kills it.
file: `CHANGELOG.md`
> * **party-mode: agent-team sync corrected to point-to-point** (#2539). Claude Code Agent Teams communicate mailbox-style, not over a shared broadcast channel, so an idle member doesn't see exchanges it isn't addressed in. Docs updated so the lead relays turns; subagent mode, which is genuinely broadcast, is unchanged.

### 31. technique: After an agent rewrites a prompt, a script diffs before and after for things a rewrite must keep character for character (template constructs, root-path variables, frontmatter, protected sections), leaving judgment of whether rules survived to a checker
file: `skills/bmad-toolsmith/scripts/cut_check.py`
> """cut_check: what a rewrite dropped that must survive character for character.
file: `skills/bmad-toolsmith/scripts/cut_check.py`
> A file's lost lists each Jinja construct ({{ }} or {% %}) and {skill-root} or {project-root} path that is
> gone, "frontmatter" when the frontmatter changed, and "protected" or "protected: <heading>" for a
> --protect file or section no longer kept word for word. Top-level missing and lost list the files with any.

### 32. instance: Review-pipeline tuning from use: severity triage must read surrounding source (call sites, guards) rather than the diff hunk, and a standalone deletion-audit layer was retired for near-zero yield against its cold-start cost (unmeasured)
file: `CHANGELOG.md`
> * **Code-review triage severity calibration hardened** (#2523). Requires reading surrounding source (call sites, guards) before rating severity instead of judging from the diff hunk alone, fixing over-rated unreachable findings, and drops a "prefer conservative when uncertain" tie-breaker that was inflating severity.
> * **Deletion audit folded into Edge Case Hunter** (#2525). Retires the standalone deletion-contract auditor layer, which added cold-start cost for near-zero yield, in favor of a gated deletion check inside Edge Case Hunter's existing turn.

### 33. finding: Dropped an ambiguous "with-argument" clause from workflow help task chaining; it caused LLMs to misinterpret help.md as skill calls (the case to avoid)
file: `CHANGELOG.md`
> * Fix workflow help task chaining by removing ambiguous "with-argument" clause that caused LLMs to misinterpret help.md as skill calls (#1740)
limits: none stated (no models or counts given)
