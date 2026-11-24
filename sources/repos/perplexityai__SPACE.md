---
repo: perplexityai__SPACE
url: https://github.com/perplexityai/SPACE
commit: 0271415a61f422c5e8bd469d7d4785e71baacd1a
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/architecture.md, docs/space/design/credential-token-exchange.md, docs/space/design/warm-pools.md, docs/warm-pools.md, docs/egress-profiles.md, docs/tls-interception-exemptions.md, scripts/benchmarks/README.md, .agents/plugins/pplx-space/skills/slop-score/SKILL.md, .agents/plugins/pplx-space/skills/slop-score/references/method.md, .agents/plugins/pplx-space/skills/slop-score/references/harness.md, .agents/plugins/pplx-space/skills/slop-score/assets/implement-prompt.md, .agents/plugins/pplx-space/skills/slop-score/assets/commit-triage-prompt.md, .agents/plugins/pplx-space/skills/slop-score/assets/meeting-prompt.md, .agents/plugins/pplx-space/skills/slop-score/assets/review-prompt.md, .agents/plugins/pplx-space/skills/slop-score/assets/report-template.md, .agents/plugins/pplx-space/skills/slop-score/scripts/justify_prompt.py, .agents/plugins/pplx-space/skills/slop-score/scripts/select_scenarios.py, .agents/plugins/pplx-space/skills/slop-score/scripts/state_card.py, .agents/plugins/pplx-space/skills/slop-score/scripts/signatures.py, .agents/plugins/AGENTS.md, .agents/plugins/pplx-space/skills/space-code-quality/SKILL.md, .agents/plugins/pplx-space/skills/space-code-quality/references/test-economy.md, .agents/plugins/pplx-space/skills/space-public-review/SKILL.md, .agents/plugins/pplx-space/skills/space-rust-development/references/review-discipline.md, .agents/plugins/pplx-space/skills/space-validation/SKILL.md, CLAUDE.md, docs/rust/space-review-lessons.md, crates/tools/archcheck/README.md, crates/l50_app/AGENTS.md]
deepened: 2026-11-16
---
SPACE (Perplexity) is a Firecracker microVM sandbox platform for agentic code execution, with an HTTP API for sandbox lifecycle, command sessions and egress policy; the repo also carries its own agent instructions and skills, including a "slop-score" skill that measures codebase maintainability by having fresh coding agents re-implement real past commits.

## Items

### 1. technique: Measure how much a codebase taxes agents: fresh agents re-implement seeded, redacted real past commits on the parent tree; record reads before first edit, cost, and copied 4-line code windows versus the original commit, with a control repo
file: `.agents/plugins/pplx-space/skills/slop-score/SKILL.md`
> 3. **Implement and measure.** Required for a deliverable; the user chooses the scale. Real past commits are triaged by a model and sampled by a seeded rule with their diffs hidden; fresh agents implement the redacted request on the parent tree with a build-tool-only shell; the coordinator verifies with the repository's own build and tests; the cross-tab measures whether the original and the agent each copied code that already existed; a model reads each agent's notes and decides, blind to the numbers, whether it met a re-derivation; a second run tests convergence; a blind pairwise review compares agent and original. Roughly $2–7 per change on a large Rust workspace, plus a control repository run the same way.
file: `.agents/plugins/pplx-space/skills/slop-score/references/method.md`
> **Measure (script).** `scripts/rederivation_crosstab.py <pre_image_tree> <original_patch> <agent_changed_dir> [ext]` reports, for the original commit and for the agent separately, how many added 4-line code windows already existed in a different file of the pre-image. Reads before first edit is the count of read, search and list tool calls the agent made before its first write or edit, from the agent's own event log. Record one row per scenario in `pass3-results.json` (schema below).

### 2. finding: Agent exploration cost before first edit varies by repo structure: ripgrep (control) 9.5 median reads with excess cost 1.05x; SPACE 36–41 reads, 5 of 10 changes met a re-derivation, excess 1.4x reads and 2.8x dollars
file: `.agents/plugins/pplx-space/skills/slop-score/references/method.md`
> Reference values (September 2026, Claude Fable 5.1 HIGH agents, ten scenarios each, two runs; meeting decided by the meeting prompt, which agreed with the hand counts on every assessed repository): ripgrep (control) 9.5 median reads, 6 of 10 met, excess cost 1.05× reads and 0.9× dollars, 0 avoidable of 12; typst 20 reads, 0 of 10 by the text pattern (not re-scored), 2 avoidable of 34; Bumblebee 27–30 reads, 4 of 5, excess 3.1×, 3 avoidable of 9; SPACE 36–41 reads, 5 of 10, excess 1.4× reads and 2.8× dollars, 8 avoidable of 29 with 6 diverged; a 33-crate open-source agent-sandbox runtime in Rust: 36–38 reads, 3 of 10, excess 2.2× reads and 1.7× dollars, 12 avoidable of 39.
limits: Claude Fable 5.1 HIGH agents; ten scenarios per repository, two runs; typst scored by text pattern and not re-scored; Bumblebee has 5 scenarios in the count; reads before first edit varied by up to 2x between runs of one scenario

### 3. finding: In calibration, three of five agent changes that compiled and consolidated correctly still had blocking defects; one reviewer claimed a compile error the build refuted; three build failures were cache artifacts; reads before first edit varied up to 2x between runs
file: `.agents/plugins/pplx-space/skills/slop-score/references/method.md`
> - **Verification tiers.** In the calibration runs, three of five agent changes that compiled and consolidated correctly still carried defects a reviewer would block on; one reviewer asserted a compile error the build refuted; three build failures were cache artifacts. Attribute every failure before it enters a rate.
> - **Spread of the instrument.** Reads before first edit varied by up to 2× between two runs of one scenario while preserving the ordering across scenarios; report medians over repeats, and never tune wording against a single run.
limits: calibration runs only; sample of five agent changes for the defect count; model and run counts not stated in this passage

### 4. idea: Agent evaluation rests on information isolation between roles: implementers never see the reference diff, reviewers never see which candidate is which, and judge models never see the numbers
file: `.agents/plugins/pplx-space/skills/slop-score/references/method.md`
> - **Isolation.** Implementing agents never see the original diff, the Pass 2 output or a prior report. Reviewers never see the mapping. The meeting and triage models never see the numbers. Those three rules are what the measurement rests on.
file: `.agents/plugins/pplx-space/skills/slop-score/SKILL.md`
> - The original commit is a task-fidelity reference only, never a quality reference. Burden is carried by reference-free metrics and by the cross-tab, which measures the original the same way as the agent.

### 5. instance: Eval harness confinement: one fresh model process per job with memory, MCP and slash commands off; classification jobs get no tools; implementers get a build-tool-only shell in a network-disabled disposable VM, because offline flags do not confine the code being built (unmeasured)
file: `.agents/plugins/pplx-space/skills/slop-score/references/harness.md`
> Pass 3 runs code from arbitrary historical commits: build scripts, procedural macros, tests, and whatever an agent decides to compile. `CARGO_NET_OFFLINE` and a shell allow-list confine the agent, not that code. Run the whole of Pass 3 (agents and coordinator verification) in a disposable, network-disabled VM or container with a minimal environment: no operator credentials or tokens in the environment, read-only mounts for the pinned checkout, throwaway build caches, and only patches and receipts copied out.
file: `.agents/plugins/pplx-space/skills/slop-score/references/harness.md`
> - Memory and session persistence off; no MCP servers; no slash commands.

### 6. finding: With the Claude CLI in headless mode and prompts disabled, a settings allow rule for Write was not honoured; the harness had to use edit-accepting mode plus explicit deny rules
file: `.agents/plugins/pplx-space/skills/slop-score/references/harness.md`
> - With the Claude CLI in headless mode, a settings allow rule for Write is not honoured when prompts are disabled; use edit-accepting mode with the job directory as cwd and explicit Write and Edit deny rules on every other added directory.
file: `.agents/plugins/pplx-space/skills/slop-score/references/harness.md`
> The harness is not bundled because it is environment glue. Build it to this specification, keep it in the campaign directory, and record what you built in the protocol log. Everything below cost a run during calibration.
limits: none stated (CLI version not given)

### 7. instance: Root agent instructions hold only repository-wide contracts; task procedures go in skills or localized AGENTS.md, and instructions must not restate what validators and CI already enforce (unmeasured)
file: `AGENTS.md`
> repository-wide contracts; task procedures belong in the matching skill,
> localized `AGENTS.md`, or maintained runbook.
file: `AGENTS.md`
> - Existing validators and CI guards are the enforcement source. Do not restate
>   their implementation in agent instructions.
file: `AGENTS.md`
> Some documents predate current code. Treat divergence as a finding to resolve,
> not automatic proof that the document is stale. Localized `AGENTS.md` files add

### 8. instance: Agent sandbox egress is composed from named additive allow profiles selected per create; wildcards are rejected, invalid config fails startup, and explicit tenant and platform denies always win (unmeasured)
file: `docs/egress-profiles.md`
> selectors fail startup. Wildcard domains are not accepted.
file: `docs/egress-profiles.md`
> Composition adds allows and exemptions without duplicates. Default-deny policies
> also receive the ECW DNS resolver allowances. Explicit tenant denies and platform
> denies still win; TLS exemptions do not themselves allow traffic.

### 9. technique: Split deterministic fact-finding from model judgment: a script computes structural signatures with no model, then one fresh, tool-limited model call judges only whether each is justified or avoidable, citing path:line, and is told not to score
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/signatures.py`
> These are facts, not findings. Pass 2 decides which are justified.
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/justify_prompt.py`
> Your only job is the judgment a script cannot make: for each signature, is the observed spread or duplication JUSTIFIED by a supported obligation, or is it avoidable structure a maintainer must reconstruct? You are not asked for a score, a band, bugs or races.
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/justify_prompt.py`
> Run the prompt with one fresh, memory-disabled model call that can Read/Glob/Grep the tree and Write only into job_dir.

### 10. technique: An LLM classifier verdict decides the headline metric, with a strict regex over the agent's notes as fallback that is labelled a lower bound, and the report records which source decided it
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/state_card.py`
> When no verdict file is given the script falls back to a strict text pattern over IMPLEMENTATION.md, which is a lower
> bound; the card records which source was used.
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/state_card.py`
>     return rows, path, "model verdicts" if verdicts is not None else "text pattern (lower bound)"
file: `.agents/plugins/pplx-space/skills/slop-score/assets/meeting-prompt.md`
> One call per scenario, no tools, blind to every number. Paste the agent's `IMPLEMENTATION.md` in place of `{account}`. Collect the replies into `meeting-verdicts.json` as `{"<scenario>": <reply>}` and pass it to `scripts/state_card.py … --meeting meeting-verdicts.json`. The reply decides the numerator of the headline rate, so keep the prompt verbatim and record model, effort and reply hashes. The script's built-in text pattern is only the fallback when this step was not run.

### 11. technique: Eval task sampling from git history: the script makes numeric exclusions (over 60 files bulk, under 15 lines trivial), a no-tool model labels only what subject and body tell, and a seeded per-commit hash order limits how far one label change moves the sample
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/select_scenarios.py`
>       bulk (> 60 files), trivial (< 15 lines). Everything else
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/select_scenarios.py`
>       orders each stratum by a seeded per-commit hash and takes the quota (so one label change moves at most one pick per stratum), fills any shortfall with the widest leftovers, and
file: `.agents/plugins/pplx-space/skills/slop-score/assets/commit-triage-prompt.md`
> Rules: judge from the subject and body only; when they are too thin to tell, label ordinary. Do not reward or penalize size. Do not use the hash or dates.

### 12. technique: Measure agent run-to-run convergence by repeating the same scenarios and comparing, per scenario, the Jaccard overlap of changed files plus reads, cost and the judged outcome across the two runs
file: `.agents/plugins/pplx-space/skills/slop-score/scripts/state_card.py`
>     """Per scenario: Jaccard of changed files, reads, cost and the met flag in both runs."""

### 13. instance: A blind pairwise code review prompt tells the judge not to reward size or thoroughness, since a smaller change that leaves deliberate copies alone can be the better one, and to cite path:line for every claim (unmeasured)
file: `.agents/plugins/pplx-space/skills/slop-score/assets/review-prompt.md`
> Then for each candidate as a whole: merge / merge with changes / reject, with reasons, risks, and what it does better than the other. Finally: which candidate would you rather merge, or incomparable, and why. Do not reward size or thoroughness for their own sake; a smaller change that leaves deliberate copies alone can be the better one.

### 14. instance: Backtesting a review skill: record expected findings independently of reviewer outputs, score each as confirmed, raised, missed or out of scope, and label examples used to revise the skill as regression cases, not evidence on unseen changes (unmeasured)
file: `.agents/plugins/pplx-space/skills/space-public-review/SKILL.md`
> Record expected findings independently of reviewer outputs. Assess each expected
> finding as confirmed, raised for review, missed, or outside the stated scope;
> record unsupported findings separately. One detected issue does not make an
> entire PR a successful detection. Preserve raw outputs, exact revisions, and
> coverage gaps. Label examples used to revise the skill as regression cases,
> not independent evidence of its performance on unseen changes.

### 15. instance: An agent review reports its scope and coverage gaps, marks itself Incomplete when a gap blocks it, and says "No findings in the reviewed scope" rather than claiming the code is safe (unmeasured)
file: `.agents/plugins/pplx-space/skills/space-public-review/SKILL.md`
> - **Coverage:** inspected areas, omitted content, and failed or truncated reads.
>   State `Incomplete` when a gap prevents completing the requested review.
file: `.agents/plugins/pplx-space/skills/space-public-review/SKILL.md`
> If nothing qualifies, say `No findings in the reviewed scope`, not that the
> repository is safe or secret-free. Keep the result in the conversation; do not

### 16. instance: Test-economy rules for agent-written changes: zero new tests is correct when no coverage gap exists, tests need an independent oracle, and review iterations revise the existing regression test instead of adding one per round (unmeasured)
file: `.agents/plugins/pplx-space/skills/space-code-quality/references/test-economy.md`
> Tests that restate the type system, re-prove a sibling layer's contract, or
> exist to make a diff look thorough cost compile time and review attention,
> and they bury the tests that matter when one fails.
file: `.agents/plugins/pplx-space/skills/space-code-quality/SKILL.md`
> - When review iteration changes a fix, revise the existing regression test's
>   inputs; do not accrete a new test per round.

### 17. instance: Agents must not claim more validation than the environment proves: no substrate proof from a macOS-only run, dependency skips are not final validation, and test fixtures fail closed when services are missing (unmeasured)
file: `.agents/plugins/pplx-space/skills/space-validation/SKILL.md`
> Choose the narrowest environment and suite that proves the affected behavior.
> Do not claim Firecracker, jailer, cgroup, namespace, btrfs, shim, or Kubernetes
> substrate proof from a macOS-only run.
file: `.agents/plugins/pplx-space/skills/space-validation/SKILL.md`
> be started. Postgres and Redis fixtures fail closed by default;
> `SPACE_TEST_DEPS_OPTIONAL=1` turns them into counted skips.

### 18. instance: SPACE keeps pre-booted paused-VM sandboxes in a warm pool because a cold Kubernetes create costs seconds on the request path; the cold on-demand create stays the correctness path and every miss falls back to it (unmeasured)
file: `docs/space/design/warm-pools.md`
> ## Why warm pools exist
>
> A cold Kubernetes create pays for pod creation, scheduling, CNI and IP
> propagation, shim startup, node-local VM boot and proxy readiness on the
> request path. That adds up to seconds. A warm pool does that work before
> demand: it keeps pods whose paused VM already runs the template. A create
> becomes a database claim plus a wake.
>
> The pool is an optimization only. The cold, on-demand create path stays the
> correctness path. Any miss, mismatch or unsafe condition falls back to it.
decision: harness-engineering/11 (condition): Creating the sandbox only on demand changes when cold creation costs seconds on the request path: pre-boot a pool, keeping on-demand creation as the fallback.

### 19. technique: SPACE sizes each warm sandbox pool from demand: one ready slot per 10 sandboxes in the last 24 hours, between a per-release floor and ceiling, with a 10-sandbox threshold so one-off templates create no floor
file: `docs/space/design/warm-pools.md`
> 3. Also select up to `retain_releases` older releases with at least 10
>    sandboxes for that exact release and policy shape in the last 24 hours,
>    busiest first.
> 4. Upsert an `autoscaler` config for each selected release, with
>    `target = min(max_ready_slots, max(min_ready_slots, ceil(demand / 10)))`.
file: `docs/space/design/warm-pools.md`
> The demand threshold and the per-policy cap stop a one-off or
> caller-controlled series of content hashes from creating unbounded floors.
> The lookback, the threshold and the ratio of one ready slot per 10 sandboxes
> are fixed in the controller.
decision: harness-engineering/11 (mechanism): Keeping resources warm is bounded by observed demand, the same pay-only-when-likely-used rule as cache warming applied to sandboxes.
