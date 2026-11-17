---
repo: perplexityai__SPACE
url: https://github.com/perplexityai/SPACE
commit: 0271415a61f422c5e8bd469d7d4785e71baacd1a
studied: 2026-11-16
files_read: [README.md, AGENTS.md, docs/architecture.md, docs/space/design/credential-token-exchange.md, docs/space/design/warm-pools.md, docs/warm-pools.md, docs/egress-profiles.md, docs/tls-interception-exemptions.md, scripts/benchmarks/README.md, .agents/plugins/pplx-space/skills/slop-score/SKILL.md, .agents/plugins/pplx-space/skills/slop-score/references/method.md, .agents/plugins/pplx-space/skills/slop-score/references/harness.md, .agents/plugins/pplx-space/skills/slop-score/assets/implement-prompt.md]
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
